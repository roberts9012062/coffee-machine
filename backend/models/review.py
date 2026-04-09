from app import db
from datetime import datetime, timezone
import json

class Review(db.Model):
    __tablename__ = 'reviews'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False)
    rating = db.Column(db.Integer, nullable=False)
    comment = db.Column(db.Text)
    images = db.Column(db.Text) # 存储图片URL列表的JSON字符串
    likes_count = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc))
    
    # 关联点赞记录
    likes = db.relationship('ReviewLike', backref='review', lazy=True, cascade="all, delete-orphan")
    
    def to_dict(self, current_user_id=None):
        images_list = []
        if self.images:
            try:
                images_list = json.loads(self.images)
            except:
                images_list = []
                
        user_info = {}
        if self.user:
            user_info = {
                'id': self.user.id,
                'username': self.user.username,
                'nickname': self.user.full_name or self.user.username,
                'avatar': self.user.avatar
            }
        
        # 添加商品信息
        product_info = {}
        if self.product:
            product_info = {
                'id': self.product.id,
                'name': self.product.name,
                'price': float(self.product.price),
                'images': self.product.images
            }
            
        is_liked = False
        if current_user_id:
            for like in self.likes:
                if like.user_id == current_user_id:
                    is_liked = True
                    break
            
        return {
            'id': self.id,
            'user_id': self.user_id,
            'user': user_info,
            'product_id': self.product_id,
            'product': product_info,
            'rating': self.rating,
            'comment': self.comment,
            'images': images_list,
            'likes_count': self.likes_count,
            'is_liked': is_liked,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }

class ReviewLike(db.Model):
    __tablename__ = 'review_likes'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    review_id = db.Column(db.Integer, db.ForeignKey('reviews.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))
    
    __table_args__ = (db.UniqueConstraint('user_id', 'review_id', name='unique_user_review_like'),)
