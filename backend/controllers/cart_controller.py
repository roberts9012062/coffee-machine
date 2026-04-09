from flask import Blueprint, request, jsonify
from app import db
from models.cart import Cart, CartItem
from models.product import Product
from models.user import User
from flask_jwt_extended import jwt_required, get_jwt_identity
import logging

logger = logging.getLogger(__name__)

cart_bp = Blueprint('cart', __name__)

def get_or_create_cart(user_id):
    cart = Cart.query.filter_by(user_id=user_id).first()
    if not cart:
        try:
            cart = Cart(user_id=user_id)
            db.session.add(cart)
            db.session.commit()
        except Exception:
            db.session.rollback()
            # 并发创建场景，再次查询
            cart = Cart.query.filter_by(user_id=user_id).first()
    return cart

@cart_bp.route('', methods=['GET'])
@jwt_required()
def get_cart():
    user_id = int(get_jwt_identity())
    cart = get_or_create_cart(user_id)
    return jsonify(cart.to_dict()), 200

@cart_bp.route('/items', methods=['POST'])
@jwt_required()
def add_item():
    user_id = int(get_jwt_identity())
    cart = get_or_create_cart(user_id)
    
    data = request.get_json()
    product_id = data.get('product_id')
    quantity = data.get('quantity', 1)
    
    if not product_id:
        return jsonify({'message': '缺少商品ID'}), 400

    product = Product.query.get(product_id)
    if not product or not product.is_active:
        return jsonify({'message': '商品不存在或已下架'}), 404

    if product.stock < quantity:
        return jsonify({'message': '库存不足'}), 400
        
    # Check if item already exists in cart
    cart_item = CartItem.query.filter_by(cart_id=cart.id, product_id=product_id).first()
    if cart_item:
        cart_item.quantity += quantity
    else:
        cart_item = CartItem(cart_id=cart.id, product_id=product_id, quantity=quantity)
        db.session.add(cart_item)
        
    try:
        db.session.commit()
        return jsonify({'message': '已添加到购物车', 'cart': cart.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('Add cart item failed: %s', e)
        return jsonify({'message': '添加购物车失败'}), 500

@cart_bp.route('/items/<int:item_id>', methods=['PUT'])
@jwt_required()
def update_item(item_id):
    user_id = int(get_jwt_identity())
    cart = Cart.query.filter_by(user_id=user_id).first()
    if not cart:
        return jsonify({'message': '购物车不存在'}), 404
        
    cart_item = CartItem.query.filter_by(id=item_id, cart_id=cart.id).first()
    if not cart_item:
        return jsonify({'message': '商品不在购物车中'}), 404
        
    data = request.get_json()
    quantity = data.get('quantity')
    
    if quantity is not None:
        if quantity <= 0:
            db.session.delete(cart_item)
        else:
            # Check stock
            if cart_item.product.stock < quantity:
                return jsonify({'message': '库存不足'}), 400
            cart_item.quantity = quantity

    try:
        db.session.commit()
        return jsonify({'message': '购物车已更新', 'cart': cart.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('Update cart item failed: %s', e)
        return jsonify({'message': '更新购物车失败'}), 500

@cart_bp.route('/items/<int:item_id>', methods=['DELETE'])
@jwt_required()
def delete_item(item_id):
    user_id = int(get_jwt_identity())
    cart = Cart.query.filter_by(user_id=user_id).first()
    if not cart:
        return jsonify({'message': '购物车不存在'}), 404
        
    cart_item = CartItem.query.filter_by(id=item_id, cart_id=cart.id).first()
    if not cart_item:
        return jsonify({'message': '商品不在购物车中'}), 404
        
    try:
        db.session.delete(cart_item)
        db.session.commit()
        return jsonify({'message': '已移除商品', 'cart': cart.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('Remove cart item failed: %s', e)
        return jsonify({'message': '移除商品失败'}), 500

@cart_bp.route('/clear', methods=['DELETE'])
@jwt_required()
def clear_cart():
    user_id = int(get_jwt_identity())
    cart = Cart.query.filter_by(user_id=user_id).first()
    if not cart:
        return jsonify({'message': '购物车不存在'}), 404
        
    try:
        CartItem.query.filter_by(cart_id=cart.id).delete()
        db.session.commit()
        return jsonify({'message': '购物车已清空', 'cart': cart.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('Clear cart failed: %s', e)
        return jsonify({'message': '清空购物车失败'}), 500

# Admin Endpoints

@cart_bp.route('/admin/carts', methods=['GET'])
@jwt_required()
def admin_get_carts():
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    if not user or not user.is_admin:
        return jsonify({'message': '需要管理员权限'}), 403
        
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    user_id_filter = request.args.get('user_id', type=int)
    
    query = Cart.query
    
    if user_id_filter:
        query = query.filter_by(user_id=user_id_filter)
        
    pagination = query.order_by(Cart.updated_at.desc()).paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'carts': [cart.to_dict() for cart in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': pagination.page
    }), 200

@cart_bp.route('/admin/items/<int:item_id>', methods=['PUT'])
@jwt_required()
def admin_update_item(item_id):
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    if not user or not user.is_admin:
        return jsonify({'message': '需要管理员权限'}), 403
        
    cart_item = CartItem.query.get(item_id)
    if not cart_item:
        return jsonify({'message': '商品不存在'}), 404
        
    data = request.get_json()
    quantity = data.get('quantity')
    
    if quantity is not None:
        if quantity <= 0:
            db.session.delete(cart_item)
        else:
            cart_item.quantity = quantity
            
    try:
        db.session.commit()
        return jsonify({'message': '已更新', 'item': cart_item.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('Admin update cart item failed: %s', e)
        return jsonify({'message': '更新失败'}), 500

@cart_bp.route('/admin/items/<int:item_id>', methods=['DELETE'])
@jwt_required()
def admin_delete_item(item_id):
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    if not user or not user.is_admin:
        return jsonify({'message': '需要管理员权限'}), 403
        
    cart_item = CartItem.query.get(item_id)
    if not cart_item:
        return jsonify({'message': '商品不存在'}), 404
        
    try:
        db.session.delete(cart_item)
        db.session.commit()
        return jsonify({'message': '已删除'}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('Admin delete cart item failed: %s', e)
        return jsonify({'message': '删除失败'}), 500
