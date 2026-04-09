import logging
from flask import Blueprint, request, jsonify
from models.quick_link import QuickLink
from app import db
from flask_jwt_extended import jwt_required, get_jwt_identity, verify_jwt_in_request
from models.user import User

quick_link_bp = Blueprint('quick_link', __name__)

logger = logging.getLogger(__name__)

def check_admin():
    verify_jwt_in_request()
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    if not user or not user.is_admin:
        return False
    return True

@quick_link_bp.route('/', methods=['GET'])
def get_quick_links():
    # Public endpoint, can be filtered by active status
    # Check if user is logged in to show auth-required links
    is_logged_in = False
    try:
        verify_jwt_in_request(optional=True)
        if get_jwt_identity():
            is_logged_in = True
    except:
        pass

    query = QuickLink.query.filter_by(is_active=True)
    
    if not is_logged_in:
        query = query.filter_by(requires_auth=False)
        
    links = query.order_by(QuickLink.sort_order.asc()).all()
    return jsonify([link.to_dict() for link in links]), 200

@quick_link_bp.route('/admin', methods=['GET'])
@jwt_required()
def get_admin_quick_links():
    """管理员获取快捷链接列表（支持分页和搜索）"""
    if not check_admin():
        return jsonify({'message': '无权限访问'}), 403
    
    # 分页参数
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    # 搜索参数
    search = request.args.get('search')
    
    # 构建查询
    query = QuickLink.query
    
    # 搜索功能
    if search:
        query = query.filter(QuickLink.title.ilike(f'%{search}%') | QuickLink.url.ilike(f'%{search}%'))
    
    # 排序：按sort_order升序
    query = query.order_by(QuickLink.sort_order.asc())
    
    # 执行分页查询
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'quick_links': [link.to_dict() for link in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': pagination.page,
        'per_page': per_page
    }), 200

@quick_link_bp.route('/', methods=['POST'])
@jwt_required()
def create_quick_link():
    if not check_admin():
        return jsonify({'message': '无权限访问'}), 403
    
    data = request.get_json()
    if not data.get('title') or not data.get('url'):
        return jsonify({'message': '标题和URL为必填项'}), 400
        
    link = QuickLink(
        title=data['title'],
        url=data['url'],
        icon=data.get('icon'),
        sort_order=data.get('sort_order', 0),
        is_active=data.get('is_active', True),
        requires_auth=data.get('requires_auth', False)
    )
    
    try:
        db.session.add(link)
        db.session.commit()
        return jsonify({'message': '快速链接创建成功', 'link': link.to_dict()}), 201
    except Exception as e:
        db.session.rollback()
        logger.error('创建失败: %s', e)
        return jsonify({'message': '创建失败'}), 500

@quick_link_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
def update_quick_link(id):
    if not check_admin():
        return jsonify({'message': '无权限访问'}), 403
    
    link = QuickLink.query.get(id)
    if not link:
        return jsonify({'message': '链接不存在'}), 404
        
    data = request.get_json()
    if 'title' in data:
        link.title = data['title']
    if 'url' in data:
        link.url = data['url']
    if 'icon' in data:
        link.icon = data['icon']
    if 'sort_order' in data:
        link.sort_order = data['sort_order']
    if 'is_active' in data:
        link.is_active = data['is_active']
    if 'requires_auth' in data:
        link.requires_auth = data['requires_auth']
        
    try:
        db.session.commit()
        return jsonify({'message': '更新成功', 'link': link.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('更新失败: %s', e)
        return jsonify({'message': '更新失败'}), 500

@quick_link_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_quick_link(id):
    if not check_admin():
        return jsonify({'message': '无权限访问'}), 403
    
    link = QuickLink.query.get(id)
    if not link:
        return jsonify({'message': '链接不存在'}), 404
        
    try:
        db.session.delete(link)
        db.session.commit()
        return jsonify({'message': '删除成功'}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('删除失败: %s', e)
        return jsonify({'message': '删除失败'}), 500

@quick_link_bp.route('/<int:id>/click', methods=['POST'])
def track_click(id):
    link = QuickLink.query.get(id)
    if not link:
        return jsonify({'message': '链接不存在'}), 404
    
    try:
        link.click_count += 1
        db.session.commit()
        return jsonify({'message': '点击记录成功', 'click_count': link.click_count}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('记录失败: %s', e)
        return jsonify({'message': '记录失败'}), 500
