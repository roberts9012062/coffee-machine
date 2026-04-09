from app import db
from datetime import datetime, timezone

class Order(db.Model):
    __tablename__ = 'orders'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    total_amount = db.Column(db.Numeric(10, 2), nullable=False)
    status = db.Column(db.String(20), default='pending')  # pending, paid, shipped, delivered, cancelled
    shipping_address = db.Column(db.Text, nullable=False)
    contact_phone = db.Column(db.String(20), nullable=False)
    payment_method = db.Column(db.String(20), nullable=False)
    tracking_number = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc))
    
    # 关系
    items = db.relationship('OrderItem', backref='order', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        from models.user import User
        
        # 获取用户信息
        user_data = None
        if self.user_id:
            user = User.query.get(self.user_id)
            if user:
                user_data = {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email
                }
        
        return {
            'id': self.id,
            'user_id': self.user_id,
            'user': user_data,
            'total_amount': float(self.total_amount),
            'status': self.status,
            'shipping_address': self.shipping_address,
            'contact_phone': self.contact_phone,
            'payment_method': self.payment_method,
            'tracking_number': self.tracking_number,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'items': [item.to_dict() for item in self.items]
        }

class OrderItem(db.Model):
    __tablename__ = 'order_items'
    
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('orders.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=True)
    quantity = db.Column(db.Integer, nullable=False, default=1)
    unit_price = db.Column(db.Numeric(10, 2), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))
    
    def to_dict(self):
        from models.product import Product
        
        data = {
            'id': self.id,
            'order_id': self.order_id,
            'product_id': self.product_id,
            'quantity': self.quantity,
            'price': float(self.unit_price),  # 前端期期price字段
            'unit_price': float(self.unit_price),
            'created_at': self.created_at.isoformat()
        }
        
        # 获取商品详细信息
        if self.product_id:
            product = Product.query.get(self.product_id)
            if product:
                data['product'] = {
                    'id': product.id,
                    'name': product.name,
                    'images': product.images
                }
            
        return data