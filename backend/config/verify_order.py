import sys
import os
import json

# Add the parent directory (backend) to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app
from models.order import Order
from models.user import User

app = create_app()

def verify_order_json():
    with app.app_context():
        user = User.query.filter_by(username='testuser').first()
        if not user:
            print("User not found")
            return
            
        orders = Order.query.filter_by(user_id=user.id).all()
        print(f"Found {len(orders)} orders")
        
        for order in orders:
            print(f"Order ID: {order.id}")
            data = order.to_dict()
            print(json.dumps(data, indent=2, ensure_ascii=False))
            
            # Check if items have product info
            for item in data['items']:
                if 'product_name' not in item:
                    print("ERROR: product_name missing in item")
                else:
                    print(f"  Item: {item['product_name']} - Image: {item.get('product_image')}")

if __name__ == '__main__':
    verify_order_json()
