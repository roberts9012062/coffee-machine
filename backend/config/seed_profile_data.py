import sys
import os
import random
from datetime import datetime, timedelta

# Add the parent directory (backend) to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app, db
from models.user import User
from models.product import Product
from models.order import Order, OrderItem
from models.favorite import Favorite
from models.category import Category

app = create_app()

def seed_data():
    with app.app_context():
        print("Starting data seeding for Profile page...")

        # 1. Create or Get User
        user = User.query.filter_by(username='testuser').first()
        if not user:
            user = User(
                username='testuser',
                email='testuser@example.com',
                full_name='测试用户',
                phone='13800138000',
                address='北京市朝阳区建国路88号'
            )
            user.set_password('123456')
            db.session.add(user)
            db.session.commit()
            print(f"Created user: {user.username}")
        else:
            print(f"User already exists: {user.username}")

        # 2. Create Categories if needed
        category = Category.query.first()
        if not category:
            category = Category(name='咖啡机', description='各类高品质咖啡机')
            db.session.add(category)
            db.session.commit()
            print("Created category")

        # 3. Create Products if needed
        products = Product.query.all()
        if len(products) < 3:
            sample_products = [
                {
                    'name': '意式全自动咖啡机',
                    'price': 2999.00,
                    'description': '一键制作，方便快捷',
                    'images': ['https://images.unsplash.com/photo-1517668808822-9ebb02f2a0e6?ixlib=rb-1.2.1&auto=format&fit=crop&w=800&q=80']
                },
                {
                    'name': '手冲咖啡套装',
                    'price': 399.00,
                    'description': '专业手冲体验',
                    'images': ['https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?ixlib=rb-1.2.1&auto=format&fit=crop&w=800&q=80']
                },
                {
                    'name': '精品咖啡豆 500g',
                    'price': 128.00,
                    'description': '埃塞俄比亚耶加雪菲',
                    'images': ['https://images.unsplash.com/photo-1559056199-641a0ac8b55e?ixlib=rb-1.2.1&auto=format&fit=crop&w=800&q=80']
                }
            ]
            
            for p_data in sample_products:
                # Check if exists
                if not Product.query.filter_by(name=p_data['name']).first():
                    p = Product(
                        name=p_data['name'],
                        price=p_data['price'],
                        description=p_data['description'],
                        images=p_data['images'],
                        stock=100,
                        category_id=category.id,
                        is_active=True
                    )
                    db.session.add(p)
            db.session.commit()
            products = Product.query.all()
            print(f"Created {len(products)} products")

        # 4. Create Order for User
        orders = Order.query.filter_by(user_id=user.id).all()
        if not orders:
            # Create a pending order
            order1 = Order(
                user_id=user.id,
                total_amount=0,
                shipping_address=user.address,
                contact_phone=user.phone,
                payment_method='alipay',
                status='pending'
            )
            
            p1 = products[0]
            item1 = OrderItem(product_id=p1.id, quantity=1, unit_price=p1.price)
            order1.items.append(item1)
            order1.total_amount = item1.unit_price * item1.quantity
            
            db.session.add(order1)
            
            # Create a delivered order
            order2 = Order(
                user_id=user.id,
                total_amount=0,
                shipping_address=user.address,
                contact_phone=user.phone,
                payment_method='wechat',
                status='delivered',
                created_at=datetime.utcnow() - timedelta(days=5)
            )
            
            p2 = products[1]
            p3 = products[2]
            item2 = OrderItem(product_id=p2.id, quantity=1, unit_price=p2.price)
            item3 = OrderItem(product_id=p3.id, quantity=2, unit_price=p3.price)
            
            order2.items.append(item2)
            order2.items.append(item3)
            order2.total_amount = (item2.unit_price * item2.quantity) + (item3.unit_price * item3.quantity)
            
            db.session.add(order2)
            db.session.commit()
            print("Created 2 orders for user")
        else:
            print(f"User already has {len(orders)} orders")

        # 5. Create Favorites for User
        favorites = Favorite.query.filter_by(user_id=user.id).all()
        if not favorites:
            # Add last product as favorite
            p_fav = products[-1]
            fav = Favorite(user_id=user.id, product_id=p_fav.id)
            try:
                db.session.add(fav)
                db.session.commit()
                print("Created favorite for user")
            except Exception as e:
                db.session.rollback() # Might be duplicate if ran before
                print(f"Could not create favorite: {e}")
        else:
            print(f"User already has {len(favorites)} favorites")

        print("Seeding completed successfully!")

if __name__ == '__main__':
    seed_data()
