from flask import Blueprint, request, jsonify
from models.order import Order, OrderItem
from models.product import Product
from app import db
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.user import User
import logging

logger = logging.getLogger(__name__)

order_bp = Blueprint('order', __name__)

@order_bp.route('', methods=['GET'])
@jwt_required()
def get_orders():
    """获取用户订单列表（支持分页、搜索和筛选）"""
    # JWT身份返回的是字符串，需要转换为整数
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    
    if not user:
        return jsonify({'message': '用户不存在'}), 404
    
    # 分页参数
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    # 状态筛选
    status = request.args.get('status')
    
    # 搜索参数（订单号或用户名）
    search = request.args.get('search')
    
    # 管理员可以查看所有订单，普通用户只能查看自己的订单
    if user.is_admin:
        query = Order.query
    else:
        query = Order.query.filter_by(user_id=user_id)
    
    # 状态筛选
    if status:
        query = query.filter_by(status=status)
    
    # 搜索功能（仅管理员）
    if user.is_admin and search:
        if search.isdigit():
            # 按订单ID搜索
            query = query.filter(Order.id == int(search))
        else:
            # 按用户名搜索
            query = query.join(User).filter(User.username.ilike(f'%{search}%'))
    
    # 排序：按创建时间倒序
    query = query.order_by(Order.created_at.desc())
    
    # 执行分页查询
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'orders': [order.to_dict() for order in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': pagination.page,
        'per_page': per_page
    }), 200

@order_bp.route('/<int:order_id>', methods=['GET'])
@jwt_required()
def get_order(order_id):
    """获取单个订单详情"""
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    
    if not user:
        return jsonify({'message': '用户不存在'}), 404
    
    order = Order.query.get(order_id)
    
    if not order:
        return jsonify({'message': '订单不存在'}), 404
    
    # 验证权限：管理员可以查看所有订单，普通用户只能查看自己的订单
    if not user.is_admin and order.user_id != user_id:
        return jsonify({'message': '无权限查看此订单'}), 403
    
    return jsonify({'order': order.to_dict()}), 200

@order_bp.route('', methods=['POST'])
@jwt_required()
def create_order():
    """创建订单"""
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    
    if not user:
        return jsonify({'message': '用户不存在'}), 404
    
    data = request.get_json()
    
    # 验证必填字段
    required_fields = ['items', 'shipping_address', 'contact_phone', 'payment_method']
    for field in required_fields:
        if field not in data:
            return jsonify({'message': f'缺少必填字段: {field}'}), 400
    
    # 验证订单项
    if not isinstance(data['items'], list) or len(data['items']) == 0:
        return jsonify({'message': '订单项不能为空'}), 400
    
    # 计算订单总金额并验证库存（使用行锁防止超卖）
    total_amount = 0
    order_items = []

    for item_data in data['items']:
        if 'product_id' not in item_data or 'quantity' not in item_data:
            return jsonify({'message': '订单项缺少product_id或quantity'}), 400

        # 使用 SELECT ... FOR UPDATE 行锁
        product = db.session.query(Product).filter(
            Product.id == item_data['product_id'],
            Product.is_active == True
        ).with_for_update().first()
        if not product:
            return jsonify({'message': f'商品ID {item_data["product_id"]} 不存在'}), 400

        if product.stock < item_data['quantity']:
            return jsonify({'message': f'商品 {product.name} 库存不足'}), 400

        # 计算商品总价
        item_total = product.price * item_data['quantity']
        total_amount += item_total

        # 创建订单项
        order_item = OrderItem(
            product_id=product.id,
            quantity=item_data['quantity'],
            unit_price=product.price
        )
        order_items.append(order_item)

        # 减少库存
        product.stock -= item_data['quantity']
    
    # 创建订单
    order = Order(
        user_id=user_id,
        total_amount=total_amount,
        shipping_address=data['shipping_address'],
        contact_phone=data['contact_phone'],
        payment_method=data['payment_method'],
        status='pending'  # 默认状态为待付款
    )
    
    # 添加订单项
    order.items = order_items
    
    try:
        db.session.add(order)
        db.session.commit()
        return jsonify({'message': '订单创建成功', 'order': order.to_dict()}), 201
    except Exception as e:
        db.session.rollback()
        logger.error('Order creation failed: %s', e)
        return jsonify({'message': '订单创建失败'}), 500

@order_bp.route('/<int:order_id>/status', methods=['PUT'])
@jwt_required()
def update_order_status(order_id):
    """更新订单状态（仅限管理员）"""
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    
    # 验证管理员权限
    if not user or not user.is_admin:
        return jsonify({'message': '无权限更新订单状态'}), 403
    
    order = Order.query.get(order_id)
    
    if not order:
        return jsonify({'message': '订单不存在'}), 404
    
    data = request.get_json()
    
    if 'status' not in data:
        return jsonify({'message': '缺少状态字段'}), 400
    
    # 验证状态值
    valid_statuses = ['pending', 'paid', 'shipped', 'delivered', 'cancelled']
    if data['status'] not in valid_statuses:
        return jsonify({'message': f'无效的状态值，有效值：{valid_statuses}'}), 400
    
    # 更新订单状态
    order.status = data['status']
    
    try:
        db.session.commit()
        return jsonify({'message': '订单状态更新成功', 'order': order.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('Order status update failed: %s', e)
        return jsonify({'message': '订单状态更新失败'}), 500

@order_bp.route('/<int:order_id>', methods=['DELETE'])
@jwt_required()
def delete_order(order_id):
    """删除订单（仅限管理员）"""
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    
    # 验证管理员权限
    if not user or not user.is_admin:
        return jsonify({'message': '无权限删除订单'}), 403
    
    order = Order.query.get(order_id)
    
    if not order:
        return jsonify({'message': '订单不存在'}), 404
    
    try:
        # 删除订单会自动删除订单项（通过级联删除）
        db.session.delete(order)
        db.session.commit()
        return jsonify({'message': '订单删除成功'}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('Order deletion failed: %s', e)
        return jsonify({'message': '订单删除失败'}), 500