from flask import Blueprint, request, jsonify
from models.review import Review, ReviewLike
from models.product import Product
from app import db
from flask_jwt_extended import jwt_required, get_jwt_identity, verify_jwt_in_request
from models.user import User
from sqlalchemy import desc
import json

review_bp = Blueprint('review', __name__)

@review_bp.route('/products/<int:product_id>/reviews', methods=['GET'])
def get_product_reviews(product_id):
    """获取商品的评价列表，支持排序、筛选和分页"""
    product = Product.query.get(product_id)
    if not product:
        return jsonify({'message': '商品不存在'}), 404
    
    # 获取参数
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 5, type=int)
    sort_by = request.args.get('sort', 'newest') # newest, rating_desc
    filter_has_image = request.args.get('has_image', 'false') == 'true'
    
    # 尝试获取当前用户ID (可选)
    current_user_id = None
    try:
        verify_jwt_in_request(optional=True)
        identity = get_jwt_identity()
        if identity:
            current_user_id = int(identity)
    except:
        pass

    # 构建查询
    query = Review.query.filter_by(product_id=product_id)
    
    # 筛选
    if filter_has_image:
        query = query.filter(Review.images != None, Review.images != '[]', Review.images != '')

    # 排序
    if sort_by == 'rating_desc':
        query = query.order_by(desc(Review.rating))
    else: # newest
        query = query.order_by(desc(Review.created_at))
        
    # 分页
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    reviews = pagination.items
    
    # 统计信息 (计算所有评论，不只是当前页)
    all_reviews = Review.query.filter_by(product_id=product_id).all()
    rating_distribution = {
        1: 0, 2: 0, 3: 0, 4: 0, 5: 0
    }
    for r in all_reviews:
        if 1 <= r.rating <= 5:
            rating_distribution[r.rating] += 1
            
    total_reviews = len(all_reviews)
    avg_rating = 0
    if total_reviews > 0:
        avg_rating = sum(r.rating for r in all_reviews) / total_reviews
        
    return jsonify({
        'reviews': [review.to_dict(current_user_id) for review in reviews],
        'pagination': {
            'page': page,
            'per_page': per_page,
            'total': pagination.total,
            'pages': pagination.pages
        },
        'summary': {
            'total': total_reviews,
            'average': round(avg_rating, 1),
            'distribution': rating_distribution
        }
    }), 200

@review_bp.route('/products/<int:product_id>/reviews', methods=['POST'])
@jwt_required()
def create_review(product_id):
    """创建商品评价"""
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    
    if not user:
        return jsonify({'message': '用户不存在'}), 404
    
    product = Product.query.get(product_id)
    if not product:
        return jsonify({'message': '商品不存在'}), 404
    
    data = request.get_json()
    
    required_fields = ['rating', 'comment']
    for field in required_fields:
        if field not in data:
            return jsonify({'message': f'缺少必填字段: {field}'}), 400
    
    if not (1 <= data['rating'] <= 5):
        return jsonify({'message': '评分必须在1-5之间'}), 400
    
    existing_review = Review.query.filter_by(user_id=user_id, product_id=product_id).first()
    if existing_review:
        return jsonify({'message': '您已评价过该商品'}), 400
    
    images_json = None
    if 'images' in data and isinstance(data['images'], list):
        images_json = json.dumps(data['images'])

    review = Review(
        user_id=user_id,
        product_id=product_id,
        rating=data['rating'],
        comment=data['comment'],
        images=images_json
    )
    
    try:
        db.session.add(review)
        db.session.commit()
        
        # 更新商品评分和评价数量
        reviews = Review.query.filter_by(product_id=product_id).all()
        total_rating = sum(review.rating for review in reviews)
        avg_rating = total_rating / len(reviews)
        
        product.rating = round(avg_rating, 1)
        product.review_count = len(reviews)
        
        db.session.commit()
        return jsonify({'message': '评价成功', 'review': review.to_dict(user_id)}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': '评价失败', 'error': str(e)}), 500

@review_bp.route('/reviews/<int:review_id>/like', methods=['POST'])
@jwt_required()
def like_review(review_id):
    """点赞/取消点赞评价"""
    user_id = int(get_jwt_identity())
    review = Review.query.get(review_id)
    if not review:
        return jsonify({'message': '评价不存在'}), 404
        
    like = ReviewLike.query.filter_by(user_id=user_id, review_id=review_id).first()
    
    try:
        if like:
            # 取消点赞
            db.session.delete(like)
            review.likes_count = max(0, review.likes_count - 1)
            action = 'unliked'
        else:
            # 点赞
            new_like = ReviewLike(user_id=user_id, review_id=review_id)
            db.session.add(new_like)
            review.likes_count += 1
            action = 'liked'
            
        db.session.commit()
        return jsonify({'message': '操作成功', 'action': action, 'likes_count': review.likes_count}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': '操作失败', 'error': str(e)}), 500

@review_bp.route('/reviews/<int:review_id>', methods=['PUT'])
@jwt_required()
def update_review(review_id):
    """更新评价"""
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    
    if not user:
        return jsonify({'message': '用户不存在'}), 404
    
    review = Review.query.get(review_id)
    if not review:
        return jsonify({'message': '评价不存在'}), 404
    
    # 验证权限：只能更新自己的评价
    if review.user_id != user_id and not user.is_admin:
        return jsonify({'message': '无权限更新该评价'}), 403
    
    data = request.get_json()
    
    # 更新评价信息
    if 'rating' in data:
        if not (1 <= data['rating'] <= 5):
            return jsonify({'message': '评分必须在1-5之间'}), 400
        review.rating = data['rating']
    
    if 'comment' in data:
        review.comment = data['comment']
        
    if 'images' in data and isinstance(data['images'], list):
        review.images = json.dumps(data['images'])
    
    try:
        db.session.commit()
        
        # 更新商品评分
        product = Product.query.get(review.product_id)
        reviews = Review.query.filter_by(product_id=review.product_id).all()
        total_rating = sum(review.rating for review in reviews)
        avg_rating = total_rating / len(reviews)
        
        product.rating = round(avg_rating, 1)
        product.review_count = len(reviews)
        
        db.session.commit()
        
        return jsonify({'message': '评价更新成功', 'review': review.to_dict(user_id)}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': '评价更新失败', 'error': str(e)}), 500

@review_bp.route('/reviews/<int:review_id>', methods=['DELETE'])
@jwt_required()
def delete_review(review_id):
    """删除评价"""
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    
    if not user:
        return jsonify({'message': '用户不存在'}), 404
    
    review = Review.query.get(review_id)
    if not review:
        return jsonify({'message': '评价不存在'}), 404
    
    # 验证权限：只能删除自己的评价或管理员删除
    if review.user_id != user_id and not user.is_admin:
        return jsonify({'message': '无权限删除该评价'}), 403
    
    product_id = review.product_id
    
    try:
        db.session.delete(review)
        
        # 更新商品评分和评价数量
        reviews = Review.query.filter_by(product_id=product_id).all()
        if reviews:
            total_rating = sum(review.rating for review in reviews)
            avg_rating = total_rating / len(reviews)
        else:
            avg_rating = 0
        
        product = Product.query.get(product_id)
        product.rating = round(avg_rating, 1)
        product.review_count = len(reviews)
        
        db.session.commit()
        return jsonify({'message': '评价删除成功'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': '评价删除失败', 'error': str(e)}), 500

@review_bp.route('/reviews', methods=['GET'])
@jwt_required()
def get_all_reviews():
    """管理员获取所有评价（支持分页、搜索和筛选）"""
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    
    if not user or not user.is_admin:
        return jsonify({'message': '无权限访问'}), 403
    
    # 分页参数
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    # 搜索和筛选参数
    search = request.args.get('search')
    rating = request.args.get('rating', type=int)
    sort_by = request.args.get('sort_by', 'created_at_desc')
    
    # 构建查询
    query = Review.query
    
    # 搜索功能（根据商品名称、用户名或评价内容）
    if search:
        query = query.join(Product).join(User).filter(
            Product.name.ilike(f'%{search}%') | 
            Review.comment.ilike(f'%{search}%') |
            User.username.ilike(f'%{search}%')
        )
    
    # 评分筛选
    if rating:
        query = query.filter_by(rating=rating)
    
    # 排序
    if sort_by == 'created_at_asc':
        query = query.order_by(Review.created_at.asc())
    elif sort_by == 'rating_desc':
        query = query.order_by(Review.rating.desc())
    elif sort_by == 'rating_asc':
        query = query.order_by(Review.rating.asc())
    else:  # created_at_desc 默认
        query = query.order_by(Review.created_at.desc())
    
    # 执行分页查询
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'reviews': [review.to_dict() for review in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'page': pagination.page,
        'per_page': per_page
    }), 200


