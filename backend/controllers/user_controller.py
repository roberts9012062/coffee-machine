from flask import Blueprint, request, jsonify
from models.user import User
from models.email_verification import EmailVerification
from models.email_template import EmailTemplate
from models.product import Product
from models.order import Order
from models.review import Review
from app import db
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from datetime import timedelta, datetime
from utils.email_sender import send_email
import secrets
import string
from werkzeug.security import generate_password_hash, check_password_hash
import logging

logger = logging.getLogger(__name__)

user_bp = Blueprint('user', __name__)

@user_bp.route('/send-verification-code', methods=['POST'])
def send_code():
    """发送注册验证码"""
    data = request.get_json()
    email = data.get('email')
    
    if not email:
        return jsonify({'message': '邮箱不能为空'}), 400
        
    # 检查邮箱是否已注册
    if User.query.filter_by(email=email).first():
        return jsonify({'message': '该邮箱已被注册'}), 400
        
    # 频率限制 (60秒)
    last_verification = EmailVerification.query.filter_by(email=email).order_by(EmailVerification.created_at.desc()).first()
    if last_verification and (datetime.now(timezone.utc) - last_verification.created_at).total_seconds() < 60:
         return jsonify({'message': '请等待60秒后再次获取验证码'}), 429
         
    # 生成6位数字验证码
    code = ''.join(secrets.choice(string.digits) for _ in range(6))
    # 哈希存储验证码
    hashed_code = generate_password_hash(code)
    
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=5)
    
    verification = EmailVerification(
        email=email,
        code=hashed_code,
        expires_at=expires_at
    )
    
    # 获取邮件模板
    template = EmailTemplate.query.filter_by(template_key='register_verification').first()
    if template:
        subject = template.subject
        body_html = template.body_html.replace('${verification_code}', code) if template.body_html else None
        body_text = template.body_text.replace('${verification_code}', code) if template.body_text else None
    else:
        subject = '注册验证码'
        body_html = f'<p>您的验证码是: <b>{code}</b></p><p>有效期为5分钟。</p>'
        body_text = f'您的验证码是: {code}。有效期为5分钟。'
        
    success, msg = send_email(email, subject, body_html, body_text)
    
    if success:
        try:
            db.session.add(verification)
            db.session.commit()
            return jsonify({'message': '验证码已发送，请注意查收'}), 200
        except Exception as e:
            db.session.rollback()
            logger.error('Failed to save verification code: %s', e)
            return jsonify({'message': '验证码保存失败'}), 500
    else:
        return jsonify({'message': '邮件发送失败', 'error': msg}), 500

@user_bp.route('/register', methods=['POST'])
def register():
    """用户注册（需验证码）"""
    data = request.get_json()
    
    # 验证必填字段
    required_fields = ['username', 'email', 'password', 'code']
    for field in required_fields:
        if field not in data:
            return jsonify({'message': f'缺少必填字段: {field}'}), 400
    
    # 验证验证码
    verification = EmailVerification.query.filter_by(email=data['email'], is_used=False).order_by(EmailVerification.created_at.desc()).first()
    
    if not verification:
        return jsonify({'message': '验证码无效或不存在'}), 400
        
    if verification.expires_at < datetime.now(timezone.utc):
        return jsonify({'message': '验证码已过期，请重新获取'}), 400
        
    if not check_password_hash(verification.code, data['code']):
        return jsonify({'message': '验证码错误'}), 400
    
    # 检查用户名是否已存在
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'message': '用户名已存在'}), 400
    
    # 检查邮箱是否已存在 (虽然发送验证码时检查过，但防止并发)
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'message': '邮箱已存在'}), 400
    
    # 创建新用户
    user = User(
        username=data['username'],
        email=data['email'],
        full_name=data.get('full_name'),
        phone=data.get('phone'),
        address=data.get('address')
    )
    
    user.set_password(data['password'])
    
    # 标记验证码已使用
    verification.is_used = True
    
    # 保存到数据库
    try:
        db.session.add(user)
        db.session.add(verification)
        db.session.commit()
        return jsonify({'message': '注册成功', 'user': user.to_dict()}), 201
    except Exception as e:
        db.session.rollback()
        logger.error('Registration failed: %s', e)
        return jsonify({'message': '注册失败'}), 500

@user_bp.route('/login', methods=['POST'])
def login():
    """用户登录（支持邮箱或用户名登录）"""
    data = request.get_json()
    
    # 验证必填字段
    if not data or 'password' not in data:
        return jsonify({'message': '缺少登录凭证或密码'}), 400
    
    # 查找用户（支持邮箱或用户名）
    user = None
    if 'email' in data:
        user = User.query.filter_by(email=data['email']).first()
    elif 'username' in data:
        user = User.query.filter_by(username=data['username']).first()
    else:
        return jsonify({'message': '缺少邮箱或用户名'}), 400
    
    # 验证密码
    if not user or not user.check_password(data['password']):
        return jsonify({'message': '登录凭证或密码错误'}), 401
    
    # 创建访问令牌，将用户ID转换为字符串
    access_token = create_access_token(identity=str(user.id), expires_delta=timedelta(hours=1))
    
    return jsonify({
        'message': '登录成功',
        'access_token': access_token,
        'user': user.to_dict()
    }), 200

@user_bp.route('/profile', methods=['GET'])
@jwt_required()
def get_profile():
    """获取当前用户信息"""
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    
    if not user:
        return jsonify({'message': '用户不存在'}), 404
    
    return jsonify({'user': user.to_dict()}), 200

@user_bp.route('/profile', methods=['PUT'])
@jwt_required()
def update_profile():
    """更新用户信息"""
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    
    if not user:
        return jsonify({'message': '用户不存在'}), 404
    
    data = request.get_json()
    
    # 更新用户信息
    if 'full_name' in data:
        user.full_name = data['full_name']
    if 'phone' in data:
        user.phone = data['phone']
    if 'address' in data:
        user.address = data['address']
    if 'password' in data and data['password']:
        user.set_password(data['password'])
    
    try:
        db.session.commit()
        return jsonify({'message': '信息更新成功', 'user': user.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('Profile update failed: %s', e)
        return jsonify({'message': '更新失败'}), 500

@user_bp.route('/admin/login', methods=['POST'])
def admin_login():
    """管理员登录"""
    data = request.get_json()
    
    # 验证必填字段
    if not data or 'username' not in data or 'password' not in data:
        return jsonify({'message': '缺少用户名或密码'}), 400
    
    # 查找用户
    user = User.query.filter_by(username=data['username']).first()
    
    # 验证密码和管理员权限
    if not user or not user.check_password(data['password']) or not user.is_admin:
        return jsonify({'message': '用户名或密码错误，或无管理员权限'}), 401
    
    # 创建访问令牌，将用户ID转换为字符串
    access_token = create_access_token(identity=str(user.id), expires_delta=timedelta(hours=1))
    
    return jsonify({
        'message': '管理员登录成功',
        'access_token': access_token,
        'user': user.to_dict()
    }), 200

@user_bp.route('/users', methods=['GET'])
@jwt_required()
def get_all_users():
    """获取所有用户（仅限管理员），支持搜索、筛选和分页"""
    user_id = int(get_jwt_identity())
    current_user = User.query.get(user_id)
    
    # 验证管理员权限
    if not current_user or not current_user.is_admin:
        return jsonify({'message': '无权限访问'}), 403
    
    # 分页参数
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    query = User.query
    
    # 搜索 (用户名或邮箱)
    search = request.args.get('search')
    if search:
        # 尝试是否为ID搜索
        if search.isdigit():
            query = query.filter((User.id == int(search)) | (User.username.ilike(f'%{search}%')) | (User.email.ilike(f'%{search}%')))
        else:
            query = query.filter((User.username.ilike(f'%{search}%')) | (User.email.ilike(f'%{search}%')))
        
    # 角色筛选
    role = request.args.get('role')
    if role == 'admin':
        query = query.filter_by(is_admin=True)
    elif role == 'user':
        query = query.filter_by(is_admin=False)
    
    # 排序：按创建时间倒序
    query = query.order_by(User.created_at.desc())
    
    # 执行分页查询
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'users': [user.to_dict() for user in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'page': pagination.page,
        'per_page': per_page
    }), 200

@user_bp.route('/users', methods=['POST'])
@jwt_required()
def create_user():
    """创建新用户（仅限管理员）"""
    current_user_id = int(get_jwt_identity())
    current_user = User.query.get(current_user_id)
    
    # 验证管理员权限
    if not current_user or not current_user.is_admin:
        return jsonify({'message': '无权限访问'}), 403
    
    data = request.get_json()
    
    # 验证必填字段
    required_fields = ['username', 'email', 'password']
    for field in required_fields:
        if field not in data or not data[field]:
            return jsonify({'message': f'缺少必填字段: {field}'}), 400
    
    # 检查用户名是否已存在
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'message': '用户名已存在'}), 400
    
    # 检查邮箱是否已存在
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'message': '邮箱已存在'}), 400
    
    # 创建新用户
    user = User(
        username=data['username'],
        email=data['email'],
        full_name=data.get('full_name'),
        phone=data.get('phone'),
        address=data.get('address'),
        is_admin=data.get('is_admin', False)
    )
    
    user.set_password(data['password'])
    
    try:
        db.session.add(user)
        db.session.commit()
        return jsonify({'message': '用户创建成功', 'user': user.to_dict()}), 201
    except Exception as e:
        db.session.rollback()
        logger.error('User creation failed: %s', e)
        return jsonify({'message': '创建用户失败'}), 500

@user_bp.route('/users/<int:user_id>', methods=['GET'])
@jwt_required()
def get_user(user_id):
    """获取用户详情（仅限管理员）"""
    current_user_id = int(get_jwt_identity())
    current_user = User.query.get(current_user_id)
    
    # 验证管理员权限
    if not current_user or not current_user.is_admin:
        return jsonify({'message': '无权限访问'}), 403
    
    user = User.query.get(user_id)
    if not user:
        return jsonify({'message': '用户不存在'}), 404
    
    return jsonify({'user': user.to_dict()}), 200

@user_bp.route('/users/<int:user_id>', methods=['PUT'])
@jwt_required()
def update_user(user_id):
    """更新用户信息（仅限管理员）"""
    current_user_id = int(get_jwt_identity())
    current_user = User.query.get(current_user_id)
    
    # 验证管理员权限
    if not current_user or not current_user.is_admin:
        return jsonify({'message': '无权限访问'}), 403
    
    user = User.query.get(user_id)
    if not user:
        return jsonify({'message': '用户不存在'}), 404
    
    data = request.get_json()
    
    # 检查用户名是否与其他用户冲突
    if 'username' in data and data['username'] != user.username:
        if User.query.filter_by(username=data['username']).first():
            return jsonify({'message': '用户名已存在'}), 400
        user.username = data['username']
    
    # 检查邮箱是否与其他用户冲突
    if 'email' in data and data['email'] != user.email:
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'message': '邮箱已存在'}), 400
        user.email = data['email']
    
    # 更新其他字段
    if 'full_name' in data:
        user.full_name = data['full_name']
    if 'phone' in data:
        user.phone = data['phone']
    if 'address' in data:
        user.address = data['address']
    
    # 更新密码
    if 'password' in data and data['password']:
        user.set_password(data['password'])
    
    # 更新管理员权限
    if 'is_admin' in data:
        # 如果是取消管理员权限，检查是否是最后一个管理员
        if user.is_admin and not data['is_admin']:
            admin_count = User.query.filter_by(is_admin=True).count()
            if admin_count <= 1:
                return jsonify({'message': '系统中至少需要保留一个管理员！'}), 400
        user.is_admin = data['is_admin']
    
    try:
        db.session.commit()
        return jsonify({'message': '用户更新成功', 'user': user.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('User update failed: %s', e)
        return jsonify({'message': '更新用户失败'}), 500

@user_bp.route('/users/<int:user_id>', methods=['DELETE'])
@jwt_required()
def delete_user(user_id):
    """删除用户（仅限管理员）"""
    current_user_id = int(get_jwt_identity())
    current_user = User.query.get(current_user_id)
    
    # 验证管理员权限
    if not current_user or not current_user.is_admin:
        return jsonify({'message': '无权限访问'}), 403
    
    # 查找要删除的用户
    user = User.query.get(user_id)
    if not user:
        return jsonify({'message': '用户不存在'}), 404
    
    # 检查是否为管理员，且是否只有一个管理员
    if user.is_admin:
        admin_count = User.query.filter_by(is_admin=True).count()
        if admin_count <= 1:
            return jsonify({'message': '系统中至少需要保留一个管理员，不能删除！'}), 400
    
    # 删除用户
    try:
        db.session.delete(user)
        db.session.commit()
        return jsonify({'message': '用户删除成功'}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('User deletion failed: %s', e)
        return jsonify({'message': '删除用户失败'}), 500

@user_bp.route('/admin/dashboard/stats', methods=['GET'])
@jwt_required()
def get_dashboard_stats():
    """获取仪表盘统计数据（仅限管理员）"""
    user_id = int(get_jwt_identity())
    current_user = User.query.get(user_id)
    
    # 验证管理员权限
    if not current_user or not current_user.is_admin:
        return jsonify({'message': '无权限访问'}), 403
    
    try:
        # 统计用户数量
        total_users = User.query.count()
        admin_users = User.query.filter_by(is_admin=True).count()
        normal_users = User.query.filter_by(is_admin=False).count()
        
        # 统计商品数量
        total_products = Product.query.count()
        active_products = Product.query.filter_by(is_active=True).count()
        inactive_products = Product.query.filter_by(is_active=False).count()
        
        # 统计订单数量
        total_orders = Order.query.count()
        pending_orders = Order.query.filter_by(status='pending').count()
        paid_orders = Order.query.filter_by(status='paid').count()
        shipped_orders = Order.query.filter_by(status='shipped').count()
        delivered_orders = Order.query.filter_by(status='delivered').count()
        cancelled_orders = Order.query.filter_by(status='cancelled').count()
        
        # 统计评价数量和平均评分
        total_reviews = Review.query.count()
        avg_rating = db.session.query(db.func.avg(Review.rating)).scalar()
        if avg_rating is None:
            avg_rating = 0.0
        else:
            avg_rating = round(float(avg_rating), 2)
        
        # 计算总收入（已付款和已完成的订单）
        total_revenue = db.session.query(db.func.sum(Order.total_amount)).filter(
            Order.status.in_(['paid', 'shipped', 'delivered'])
        ).scalar()
        if total_revenue is None:
            total_revenue = 0.0
        else:
            total_revenue = float(total_revenue)
        
        # 获取最近5条订单（join User 避免 N+1）
        recent_orders = Order.query.join(User, Order.user_id == User.id, isouter=True).order_by(Order.created_at.desc()).limit(5).all()
        recent_orders_data = []
        for order in recent_orders:
            order_user = User.query.get(order.user_id) if order.user_id else None
            recent_orders_data.append({
                'id': order.id,
                'user': {
                    'id': order_user.id if order_user else None,
                    'username': order_user.username if order_user else '未知用户'
                },
                'total_amount': float(order.total_amount),
                'status': order.status,
                'created_at': order.created_at.isoformat() if order.created_at else None
            })
        
        return jsonify({
            'users': {
                'total': total_users,
                'admin': admin_users,
                'normal': normal_users
            },
            'products': {
                'total': total_products,
                'active': active_products,
                'inactive': inactive_products
            },
            'orders': {
                'total': total_orders,
                'pending': pending_orders,
                'paid': paid_orders,
                'shipped': shipped_orders,
                'delivered': delivered_orders,
                'cancelled': cancelled_orders
            },
            'reviews': {
                'total': total_reviews,
                'average_rating': avg_rating
            },
            'revenue': {
                'total': total_revenue
            },
            'recent_orders': recent_orders_data
        }), 200
    except Exception as e:
        logger.error('Dashboard stats query failed: %s', e)
        return jsonify({'message': '获取统计数据失败'}), 500
