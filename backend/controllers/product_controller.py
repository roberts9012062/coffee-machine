from flask import Blueprint, request, jsonify
from models.product import Product
from models.category import Category
from app import db
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.user import User
import logging

logger = logging.getLogger(__name__)

product_bp = Blueprint('product', __name__)

@product_bp.route('', methods=['GET'])
def get_products():
    """获取商品列表"""
    # 解析查询参数
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    category_id = request.args.get('category_id', type=int)
    search = request.args.get('search', '')
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)
    show_all = request.args.get('show_all', type=bool, default=False)
    
    # 构建查询
    query = Product.query
    
    # 非管理员只显示活跃商品，管理员可以通过show_all参数查看所有商品
    if not show_all:
        query = query.filter_by(is_active=True)
    
    # 分类筛选
    if category_id:
        query = query.filter_by(category_id=category_id)
    
    # 搜索筛选
    if search:
        query = query.filter(Product.name.ilike(f'%{search}%') | Product.description.ilike(f'%{search}%'))
    
    # 价格范围筛选
    if min_price is not None:
        query = query.filter(Product.price >= min_price)
    if max_price is not None:
        query = query.filter(Product.price <= max_price)
    
    # 分页查询
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'products': [product.to_dict() for product in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': pagination.page
    }), 200

@product_bp.route('/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """获取单个商品详情"""
    product = Product.query.get(product_id)
    
    if not product or not product.is_active:
        return jsonify({'message': '商品不存在'}), 404
    
    return jsonify({'product': product.to_dict()}), 200

@product_bp.route('', methods=['POST'])
@jwt_required()
def create_product():
    """创建商品（仅限管理员）"""
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    
    # 验证管理员权限
    if not user or not user.is_admin:
        return jsonify({'message': '无权限创建商品'}), 403
    
    data = request.get_json()
    
    # 验证必填字段
    required_fields = ['name', 'price', 'stock']
    for field in required_fields:
        if field not in data:
            return jsonify({'message': f'缺少必填字段: {field}'}), 400
    
    # 验证分类是否存在
    if 'category_id' in data and data['category_id']:
        category = Category.query.get(data['category_id'])
        if not category:
            return jsonify({'message': '分类不存在'}), 400
    
    # 创建商品
    product = Product(
        name=data['name'],
        description=data.get('description'),
        price=data['price'],
        stock=data['stock'],
        category_id=data.get('category_id'),
        brand=data.get('brand'),
        model=data.get('model'),
        color=data.get('color'),
        features=data.get('features', []),
        images=data.get('images', [])
    )
    
    try:
        db.session.add(product)
        db.session.commit()
        return jsonify({'message': '商品创建成功', 'product': product.to_dict()}), 201
    except Exception as e:
        db.session.rollback()
        logger.error('Product creation failed: %s', e)
        return jsonify({'message': '商品创建失败'}), 500

@product_bp.route('/<int:product_id>', methods=['PUT'])
@jwt_required()
def update_product(product_id):
    """更新商品信息（仅限管理员）"""
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    
    # 验证管理员权限
    if not user or not user.is_admin:
        return jsonify({'message': '无权限更新商品'}), 403
    
    product = Product.query.get(product_id)
    
    if not product:
        return jsonify({'message': '商品不存在'}), 404
    
    data = request.get_json()
    
    # 更新商品信息
    if 'name' in data:
        product.name = data['name']
    if 'description' in data:
        product.description = data['description']
    if 'price' in data:
        product.price = data['price']
    if 'stock' in data:
        product.stock = data['stock']
    if 'category_id' in data:
        # 验证分类是否存在
        if data['category_id']:
            category = Category.query.get(data['category_id'])
            if not category:
                return jsonify({'message': '分类不存在'}), 400
        product.category_id = data['category_id']
    if 'brand' in data:
        product.brand = data['brand']
    if 'model' in data:
        product.model = data['model']
    if 'color' in data:
        product.color = data['color']
    if 'features' in data:
        product.features = data['features']
    if 'images' in data:
        product.images = data['images']
    if 'is_active' in data:
        product.is_active = data['is_active']
    
    try:
        db.session.commit()
        return jsonify({'message': '商品更新成功', 'product': product.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('Product update failed: %s', e)
        return jsonify({'message': '商品更新失败'}), 500

@product_bp.route('/<int:product_id>', methods=['DELETE'])
@jwt_required()
def delete_product(product_id):
    """删除商品（仅限管理员）"""
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    
    # 验证管理员权限
    if not user or not user.is_admin:
        return jsonify({'message': '无权限删除商品'}), 403
    
    product = Product.query.get(product_id)
    
    if not product:
        return jsonify({'message': '商品不存在'}), 404
    
    try:
        # 尝试物理删除
        db.session.delete(product)
        db.session.commit()
        return jsonify({'message': '商品删除成功'}), 200
    except Exception as e:
        db.session.rollback()
        # 检查是否是外键约束错误
        if 'foreign key constraint' in str(e).lower():
            return jsonify({'message': '无法删除：该商品已被订单或其他数据引用，请尝试下架商品'}), 400
        logger.error('Product deletion failed: %s', e)
        return jsonify({'message': '商品删除失败'}), 500

from datetime import datetime, timezone, timedelta
from models.featured_product import FeaturedProduct

@product_bp.route('/featured', methods=['GET'])
def get_featured_products():
    """获取热门推荐商品"""
    try:
        now = datetime.now(timezone.utc)
        # Join with Product to ensure product exists and is active
        query = db.session.query(FeaturedProduct).join(Product).filter(Product.is_active == True)
        
        # Filter by time range if set
        featured_items = query.order_by(FeaturedProduct.sort_order).all()
        
        valid_products = []
        for item in featured_items:
            # Check time range
            if item.start_time and item.start_time > now:
                continue
            if item.end_time and item.end_time < now:
                continue
            if item.product:
                valid_products.append(item.product.to_dict())
                
        # If no manual configuration, fallback to top rated
        if not valid_products:
             fallback_products = Product.query.filter_by(is_active=True).order_by(Product.rating.desc()).limit(8).all()
             valid_products = [p.to_dict() for p in fallback_products]
             
        return jsonify({'products': valid_products}), 200
    except Exception as e:
        logger.error('Get featured products failed: %s', e)
        return jsonify({'message': '获取推荐商品失败'}), 500

@product_bp.route('/new-arrivals', methods=['GET'])
def get_new_arrivals():
    """获取新品上市 (最近30天)"""
    try:
        thirty_days_ago = datetime.now(timezone.utc) - timedelta(days=30)
        products = Product.query.filter(
            Product.is_active == True,
            Product.created_at >= thirty_days_ago
        ).order_by(Product.created_at.desc()).limit(12).all()
        
        return jsonify({'products': [p.to_dict() for p in products]}), 200
    except Exception as e:
        logger.error('Get new arrivals failed: %s', e)
        return jsonify({'message': '获取新品失败'}), 500