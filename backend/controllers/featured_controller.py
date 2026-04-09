import logging
from flask import Blueprint, request, jsonify
from app import db
from models.featured_product import FeaturedProduct
from models.product import Product
from models.user import User
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime, timezone

featured_bp = Blueprint('featured', __name__)

logger = logging.getLogger(__name__)

@featured_bp.route('/public', methods=['GET'])
def get_public_featured():
    """公共端点 - 获取推荐产品列表"""
    try:
        now = datetime.now(timezone.utc)
        # 查询所有推荐产品
        query = FeaturedProduct.query
        featured_items = query.order_by(FeaturedProduct.sort_order).all()
        
        valid_products = []
        for item in featured_items:
            # 检查时间范围
            if item.start_time and item.start_time > now:
                continue
            if item.end_time and item.end_time < now:
                continue
            # 确保产品存在且激活
            if item.product and item.product.is_active:
                valid_products.append(item.to_dict())
        
        return jsonify({'products': valid_products}), 200
    except Exception as e:
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500

@featured_bp.route('', methods=['GET'])
@jwt_required()
def get_all_featured():
    """管理员获取所有推荐商品（支持分页和搜索）"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user or not user.is_admin:
            return jsonify({'message': 'Admin access required'}), 403
        
        # 分页参数
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        # 搜索参数
        search = request.args.get('search')
        
        # 构建查询
        query = FeaturedProduct.query
        
        # 搜索功能（根据商品名称）
        if search:
            query = query.join(Product).filter(Product.name.ilike(f'%{search}%'))
        
        # 排序：按sort_order升序
        query = query.order_by(FeaturedProduct.sort_order)
        
        # 执行分页查询
        pagination = query.paginate(page=page, per_page=per_page, error_out=False)
        
        return jsonify({
            'featured_products': [item.to_dict() for item in pagination.items],
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': pagination.page,
            'per_page': per_page
        }), 200
    except Exception as e:
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500

@featured_bp.route('', methods=['POST'])
@jwt_required()
def add_featured():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user or not user.is_admin:
            return jsonify({'message': 'Admin access required'}), 403
            
        data = request.get_json()
        product_ids = data.get('product_ids', [])
        
        if not product_ids:
            return jsonify({'message': 'No products selected'}), 400
            
        added_count = 0
        for pid in product_ids:
            # Check if already featured
            exists = FeaturedProduct.query.filter_by(product_id=pid).first()
            if not exists:
                new_featured = FeaturedProduct(
                    product_id=pid,
                    sort_order=0
                )
                db.session.add(new_featured)
                added_count += 1
        
        db.session.commit()
        
        # Log operation (mock)
        print(f"[AUDIT] User {user.username} added {added_count} products to featured list")
        
        return jsonify({'message': f'Added {added_count} products to featured list'}), 201
    except Exception as e:
        db.session.rollback()
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500

@featured_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
def update_featured(id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user or not user.is_admin:
            return jsonify({'message': 'Admin access required'}), 403
            
        featured = FeaturedProduct.query.get_or_404(id)
        data = request.get_json()
        
        if 'sort_order' in data:
            featured.sort_order = data['sort_order']
        
        if 'is_active' in data:
            featured.is_active = data['is_active']
            
        if 'start_time' in data:
            if data['start_time']:
                try:
                    featured.start_time = datetime.fromisoformat(data['start_time'].replace('Z', '+00:00'))
                except:
                    pass
            else:
                featured.start_time = None
                
        if 'end_time' in data:
            if data['end_time']:
                try:
                    featured.end_time = datetime.fromisoformat(data['end_time'].replace('Z', '+00:00'))
                except:
                    pass
            else:
                featured.end_time = None
                
        db.session.commit()
        return jsonify({'message': 'Updated successfully', 'featured_product': featured.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500

@featured_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
def remove_featured(id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user or not user.is_admin:
            return jsonify({'message': 'Admin access required'}), 403
            
        featured = FeaturedProduct.query.get_or_404(id)
        db.session.delete(featured)
        db.session.commit()
        return jsonify({'message': 'Removed successfully'}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500

@featured_bp.route('/reorder', methods=['POST'])
@jwt_required()
def reorder_featured():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        if not user or not user.is_admin:
            return jsonify({'message': 'Admin access required'}), 403

        data = request.get_json()
        items = data.get('items', [])
        
        for item in items:
            featured = FeaturedProduct.query.get(item['id'])
            if featured:
                featured.sort_order = item['sort_order']
        
        db.session.commit()
        return jsonify({'message': 'Reordered successfully'}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('Operation failed: %s', e)
        return jsonify({'message': '操作失败'}), 500
