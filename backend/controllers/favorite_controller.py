import logging
from flask import Blueprint, request, jsonify
from models.favorite import Favorite
from models.product import Product
from app import db
from flask_jwt_extended import jwt_required, get_jwt_identity

favorite_bp = Blueprint('favorite', __name__)

logger = logging.getLogger(__name__)

@favorite_bp.route('', methods=['GET'])
@jwt_required()
def get_favorites():
    """获取用户收藏列表"""
    user_id = int(get_jwt_identity())
    favorites = Favorite.query.filter_by(user_id=user_id).order_by(Favorite.created_at.desc()).all()
    return jsonify({'favorites': [f.to_dict() for f in favorites]}), 200

@favorite_bp.route('', methods=['POST'])
@jwt_required()
def add_favorite():
    """添加收藏"""
    user_id = int(get_jwt_identity())
    data = request.get_json()
    product_id = data.get('product_id')
    
    if not product_id:
        return jsonify({'message': '缺少商品ID'}), 400
        
    product = Product.query.get(product_id)
    if not product:
        return jsonify({'message': '商品不存在'}), 404
        
    existing = Favorite.query.filter_by(user_id=user_id, product_id=product_id).first()
    if existing:
        return jsonify({'message': '商品已在收藏列表中'}), 400
        
    favorite = Favorite(user_id=user_id, product_id=product_id)
    
    try:
        db.session.add(favorite)
        db.session.commit()
        return jsonify({'message': '收藏成功', 'favorite': favorite.to_dict()}), 201
    except Exception as e:
        db.session.rollback()
        logger.error('收藏失败: %s', e)
        return jsonify({'message': '收藏失败'}), 500

@favorite_bp.route('/<int:favorite_id>', methods=['DELETE'])
@jwt_required()
def remove_favorite(favorite_id):
    """移除收藏 (通过收藏ID)"""
    user_id = int(get_jwt_identity())
    favorite = Favorite.query.get(favorite_id)
    
    if not favorite:
        return jsonify({'message': '收藏记录不存在'}), 404
        
    if favorite.user_id != user_id:
        return jsonify({'message': '无权限操作'}), 403
        
    try:
        db.session.delete(favorite)
        db.session.commit()
        return jsonify({'message': '已取消收藏'}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('取消收藏失败: %s', e)
        return jsonify({'message': '取消收藏失败'}), 500

@favorite_bp.route('/product/<int:product_id>', methods=['DELETE'])
@jwt_required()
def remove_favorite_by_product(product_id):
    """移除收藏 (通过商品ID)"""
    user_id = int(get_jwt_identity())
    favorite = Favorite.query.filter_by(user_id=user_id, product_id=product_id).first()
    
    if not favorite:
        return jsonify({'message': '未收藏该商品'}), 404
        
    try:
        db.session.delete(favorite)
        db.session.commit()
        return jsonify({'message': '已取消收藏'}), 200
    except Exception as e:
        db.session.rollback()
        logger.error('取消收藏失败: %s', e)
        return jsonify({'message': '取消收藏失败'}), 500
