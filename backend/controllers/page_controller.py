import logging
from flask import Blueprint, request, jsonify
from models.page import Page
from app import db
from flask_jwt_extended import jwt_required, get_jwt_identity, verify_jwt_in_request
from models.user import User

page_bp = Blueprint('page', __name__)

logger = logging.getLogger(__name__)

def check_admin():
    verify_jwt_in_request()
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    if not user or not user.is_admin:
        return False
    return True

@page_bp.route('/', methods=['GET'])
def get_pages():
    """获取页面列表（支持分页和搜索）"""
    # 分页参数
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    # 搜索参数
    search = request.args.get('search')
    
    # 显示所有页面（仅管理员）
    show_all = request.args.get('show_all', 'false').lower() == 'true'
    
    if show_all:
        try:
            if not check_admin():
                return jsonify({'message': '无权限查看所有页面'}), 403
            query = Page.query
        except:
             # If auth check fails, fallback to public pages only
             query = Page.query.filter_by(is_active=True)
    else:
        query = Page.query.filter_by(is_active=True)
    
    # 搜索功能
    if search:
        query = query.filter(Page.title.ilike(f'%{search}%') | Page.slug.ilike(f'%{search}%'))
    
    # 排序：按创建时间倒序
    query = query.order_by(Page.created_at.desc())
    
    # 执行分页查询
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    
    # Return minimal info for list
    return jsonify({
        'pages': [{
            'id': p.id,
            'title': p.title,
            'slug': p.slug,
            'is_active': p.is_active,
            'requires_auth': p.requires_auth,
            'view_count': getattr(p, 'view_count', 0),
            'updated_at': p.updated_at.isoformat()
        } for p in pagination.items],
        'total': pagination.total,
        'total_pages': pagination.pages,
        'current_page': pagination.page,
        'per_page': per_page
    }), 200

@page_bp.route('/<slug>', methods=['GET'])
def get_page_by_slug(slug):
    page = Page.query.filter_by(slug=slug).first()
    if not page:
        return jsonify({'message': '页面不存在'}), 404
        
    if not page.is_active:
        # Check if admin to allow preview
        is_admin = False
        try:
            is_admin = check_admin()
        except:
            pass
        
        if not is_admin:
             return jsonify({'message': '页面不存在'}), 404

    if page.requires_auth:
        try:
            verify_jwt_in_request()
        except:
            return jsonify({'message': '请先登录'}), 401

    # Increment view count
    try:
        page.view_count += 1
        db.session.commit()
    except:
        pass

    return jsonify(page.to_dict()), 200

@page_bp.route('/', methods=['POST'])
@jwt_required()
def create_page():
    if not check_admin():
        return jsonify({'message': '无权限访问'}), 403
    
    data = request.get_json()
    if not data.get('title') or not data.get('slug') or not data.get('content'):
        return jsonify({'message': '标题、别名和内容为必填项'}), 400
        
    if Page.query.filter_by(slug=data['slug']).first():
        return jsonify({'message': '页面别名已存在'}), 400
        
    page = Page(
        title=data['title'],
        slug=data['slug'],
        content=data['content'],
        is_active=data.get('is_active', True),
        requires_auth=data.get('requires_auth', False)
    )
    
    try:
        db.session.add(page)
        db.session.commit()
        return jsonify({'message': '页面创建成功', 'page': page.to_dict()}), 201
    except Exception as e:
        db.session.rollback()
        logger.error('创建失败: %s', e)
        return jsonify({'message': '创建失败'}), 500

@page_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
def update_page(id):
    if not check_admin():
        return jsonify({'message': '无权限访问'}), 403
    
    page = Page.query.get(id)
    if not page:
        return jsonify({'message': '页面不存在'}), 404
        
    data = request.get_json()
    
    if 'slug' in data and data['slug'] != page.slug:
        if Page.query.filter_by(slug=data['slug']).first():
            return jsonify({'message': '页面别名已存在'}), 400
            
    if 'title' in data:
        page.title = data['title']
    if 'slug' in data:
        page.slug = data['slug']
    if 'content' in data:
        page.content = data['content']
    if 'is_active' in data:
        page.is_active = data['is_active']
    if 'requires_auth' in data:
        page.requires_auth = data['requires_auth']
        
    try:
        db.session.commit()
        return jsonify({'message': '更新成功', 'page': page.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('更新失败: %s', e)
        return jsonify({'message': '更新失败'}), 500

@page_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_page(id):
    if not check_admin():
        return jsonify({'message': '无权限访问'}), 403
    
    page = Page.query.get(id)
    if not page:
        return jsonify({'message': '页面不存在'}), 404
        
    try:
        db.session.delete(page)
        db.session.commit()
        return jsonify({'message': '删除成功'}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('删除失败: %s', e)
        return jsonify({'message': '删除失败'}), 500
