import logging
from flask import Blueprint, request, jsonify
from models.category import Category
from app import db
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.user import User

category_bp = Blueprint('category', __name__)

logger = logging.getLogger(__name__)

@category_bp.route('', methods=['GET'])
def get_categories():
    """获取分类列表（支持分页和搜索）"""
    # 分页参数
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    # 搜索参数
    search = request.args.get('search')
    
    # 构建查询
    query = Category.query
    
    # 搜索功能
    if search:
        query = query.filter(Category.name.ilike(f'%{search}%'))
    
    # 排序：按创建时间倒序
    query = query.order_by(Category.created_at.desc())
    
    # 执行分页查询
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'categories': [category.to_dict() for category in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': pagination.page,
        'per_page': per_page
    }), 200

@category_bp.route('/<int:category_id>', methods=['GET'])
def get_category(category_id):
    """获取单个分类详情"""
    category = Category.query.get(category_id)
    if not category:
        return jsonify({'message': '分类不存在'}), 404
    return jsonify({'category': category.to_dict()}), 200

@category_bp.route('', methods=['POST'])
@jwt_required()
def create_category():
    """创建分类（仅限管理员）"""
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    
    # 验证管理员权限
    if not user or not user.is_admin:
        return jsonify({'message': '无权限创建分类'}), 403
    
    data = request.get_json()
    
    # 验证必填字段
    if not data or 'name' not in data:
        return jsonify({'message': '缺少分类名称'}), 400
    
    # 检查分类名称是否已存在
    if Category.query.filter_by(name=data['name']).first():
        return jsonify({'message': '分类名称已存在'}), 400
    
    # 创建分类
    category = Category(
        name=data['name'],
        description=data.get('description')
    )
    
    try:
        db.session.add(category)
        db.session.commit()
        return jsonify({'message': '分类创建成功', 'category': category.to_dict()}), 201
    except Exception as e:
        db.session.rollback()
        logger.error('分类创建失败: %s', e)
        return jsonify({'message': '分类创建失败'}), 500

@category_bp.route('/<int:category_id>', methods=['PUT'])
@jwt_required()
def update_category(category_id):
    """更新分类（仅限管理员）"""
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    
    # 验证管理员权限
    if not user or not user.is_admin:
        return jsonify({'message': '无权限更新分类'}), 403
    
    category = Category.query.get(category_id)
    if not category:
        return jsonify({'message': '分类不存在'}), 404
    
    data = request.get_json()
    
    # 更新分类信息
    if 'name' in data:
        # 检查分类名称是否已存在（排除当前分类）
        existing_category = Category.query.filter_by(name=data['name']).filter(Category.id != category_id).first()
        if existing_category:
            return jsonify({'message': '分类名称已存在'}), 400
        category.name = data['name']
    
    if 'description' in data:
        category.description = data['description']
    
    try:
        db.session.commit()
        return jsonify({'message': '分类更新成功', 'category': category.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('分类更新失败: %s', e)
        return jsonify({'message': '分类更新失败'}), 500

@category_bp.route('/<int:category_id>', methods=['DELETE'])
@jwt_required()
def delete_category(category_id):
    """删除分类（仅限管理员）"""
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    
    # 验证管理员权限
    if not user or not user.is_admin:
        return jsonify({'message': '无权限删除分类'}), 403
    
    category = Category.query.get(category_id)
    if not category:
        return jsonify({'message': '分类不存在'}), 404
    
    try:
        db.session.delete(category)
        db.session.commit()
        return jsonify({'message': '分类删除成功'}), 200
    except Exception as e:
        db.session.rollback()
        # 检查是否是外键约束错误
        if 'foreign key constraint' in str(e).lower():
            return jsonify({'message': '无法删除：该分类下还有商品，请先删除或移动相关商品', '}), 400
        logger.error('分类删除失败: %s', e)
        return jsonify({'message': '分类删除失败'}), 500