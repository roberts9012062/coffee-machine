import logging
from flask import Blueprint, request, jsonify
from app import db
from models.menu import Menu
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.user import User

menu_bp = Blueprint('menu', __name__)

logger = logging.getLogger(__name__)

def log_audit(action, user_id, details):
    # In a real enterprise app, this would write to a database or audit log service
    print(f"[AUDIT] User {user_id} performed {action}: {details}")

@menu_bp.route('', methods=['GET'])
def get_menus():
    """获取菜单列表（支持分页和搜索）"""
    try:
        # 分页参数
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        # 搜索参数
        search = request.args.get('search')
        
        # 构建查询 - 只获取根菜单
        query = Menu.query.filter_by(parent_id=None)
        
        # 搜索功能
        if search:
            query = query.filter(Menu.title.ilike(f'%{search}%') | Menu.url.ilike(f'%{search}%'))
        
        # 排序：按sort_order升序
        query = query.order_by(Menu.sort_order)
        
        # 执行分页查询
        pagination = query.paginate(page=page, per_page=per_page, error_out=False)
        
        return jsonify({
            'menus': [menu.to_dict() for menu in pagination.items],
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': pagination.page,
            'per_page': per_page
        }), 200
    except Exception as e:
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500

@menu_bp.route('', methods=['POST'])
@jwt_required()
def create_menu():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user or not user.is_admin:
            return jsonify({'message': 'Admin access required'}), 403

        data = request.get_json()
        
        # Validation
        if not data.get('title') or not data.get('url'):
            return jsonify({'message': 'Title and URL are required'}), 400

        new_menu = Menu(
            parent_id=data.get('parent_id'),
            title=data.get('title'),
            url=data.get('url'),
            icon=data.get('icon'),
            sort_order=data.get('sort_order', 0),
            is_active=data.get('is_active', True),
            requires_auth=data.get('requires_auth', False)
        )
        
        db.session.add(new_menu)
        db.session.commit()
        
        log_audit('CREATE_MENU', current_user_id, f"Created menu {new_menu.title}")
        
        return jsonify({'message': 'Menu created successfully', 'menu': new_menu.to_dict()}), 201
    except Exception as e:
        db.session.rollback()
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500

@menu_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
def update_menu(id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user or not user.is_admin:
            return jsonify({'message': 'Admin access required'}), 403

        menu = Menu.query.get_or_404(id)
        data = request.get_json()
        
        menu.title = data.get('title', menu.title)
        menu.url = data.get('url', menu.url)
        menu.icon = data.get('icon', menu.icon)
        menu.sort_order = data.get('sort_order', menu.sort_order)
        menu.is_active = data.get('is_active', menu.is_active)
        menu.requires_auth = data.get('requires_auth', menu.requires_auth)
        menu.parent_id = data.get('parent_id', menu.parent_id)
        
        db.session.commit()
        
        log_audit('UPDATE_MENU', current_user_id, f"Updated menu {menu.id}")
        
        return jsonify({'message': 'Menu updated successfully', 'menu': menu.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500

@menu_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_menu(id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user or not user.is_admin:
            return jsonify({'message': 'Admin access required'}), 403

        menu = Menu.query.get_or_404(id)
        
        # Check if has children
        if menu.children:
             return jsonify({'message': 'Cannot delete menu with children'}), 400
             
        db.session.delete(menu)
        db.session.commit()
        
        log_audit('DELETE_MENU', current_user_id, f"Deleted menu {id}")
        
        return jsonify({'message': 'Menu deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500

@menu_bp.route('/reorder', methods=['POST'])
@jwt_required()
def reorder_menus():
    """批量更新菜单排序和父级关系"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user or not user.is_admin:
            return jsonify({'message': 'Admin access required'}), 403

        data = request.get_json()
        # Expecting a list of {id: 1, sort_order: 1, parent_id: null/int}
        items = data.get('items', [])
        
        for item in items:
            menu = Menu.query.get(item['id'])
            if menu:
                menu.sort_order = item.get('sort_order', menu.sort_order)
                # 支持更新父级关系
                if 'parent_id' in item:
                    menu.parent_id = item['parent_id']
        
        db.session.commit()
        log_audit('REORDER_MENU', current_user_id, "Reordered menus")
        
        return jsonify({'message': 'Menus reordered successfully'}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500
