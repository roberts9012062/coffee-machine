import unittest
import json
import sys
import os
from flask_jwt_extended import create_access_token

# Add backend to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app, db
from models.user import User
from models.product import Product
from models.order import Order
from models.favorite import Favorite

class TestProfileFlow(unittest.TestCase):
    def setUp(self):
        self.app = create_app(test_config={
            'TESTING': True,
            'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:'
        })
        self.client = self.app.test_client()
        
        with self.app.app_context():
            db.create_all()
            
            # Create test user
            user = User(username='test_user', email='test@example.com')
            user.set_password('password123')
            db.session.add(user)
            
            # Create test product
            product = Product(name='Test Coffee', price=100.0, stock=10)
            db.session.add(product)
            db.session.commit()
            
            # Store IDs for tests
            self.user_id = user.id
            self.product_id = product.id
            
            # Create access token
            self.token = create_access_token(identity=str(user.id))
            self.headers = {'Authorization': f'Bearer {self.token}'}

    def tearDown(self):
        with self.app.app_context():
            db.session.remove()
            db.drop_all()

    # --- Profile Tests ---
    def test_get_profile_success(self):
        response = self.client.get('/api/users/profile', headers=self.headers)
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['user']['username'], 'test_user')

    def test_get_profile_unauthorized(self):
        response = self.client.get('/api/users/profile')
        self.assertEqual(response.status_code, 401)

    # --- Order Tests ---
    def test_get_orders_empty(self):
        response = self.client.get('/api/orders', headers=self.headers)
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(len(data['orders']), 0)

    def test_create_and_get_orders(self):
        # Create order
        order_data = {
            'items': [{'product_id': self.product_id, 'quantity': 2}],
            'shipping_address': 'Test Address',
            'contact_phone': '1234567890',
            'payment_method': 'alipay'
        }
        create_resp = self.client.post('/api/orders', json=order_data, headers=self.headers)
        self.assertEqual(create_resp.status_code, 201)
        
        # Get orders
        response = self.client.get('/api/orders', headers=self.headers)
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(len(data['orders']), 1)
        self.assertEqual(data['orders'][0]['total_amount'], 200.0)

    # --- Favorite Tests ---
    def test_get_favorites_empty(self):
        response = self.client.get('/api/favorites', headers=self.headers)
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(len(data['favorites']), 0)

    def test_add_and_get_favorite(self):
        # Add favorite
        add_resp = self.client.post('/api/favorites', json={'product_id': self.product_id}, headers=self.headers)
        self.assertEqual(add_resp.status_code, 201)
        
        # Get favorites
        response = self.client.get('/api/favorites', headers=self.headers)
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(len(data['favorites']), 1)
        self.assertEqual(data['favorites'][0]['product']['name'], 'Test Coffee')

    def test_remove_favorite(self):
        # Add first
        with self.app.app_context():
            fav = Favorite(user_id=self.user_id, product_id=self.product_id)
            db.session.add(fav)
            db.session.commit()
            fav_id = fav.id

        # Remove
        response = self.client.delete(f'/api/favorites/{fav_id}', headers=self.headers)
        self.assertEqual(response.status_code, 200)
        
        # Verify empty
        check_resp = self.client.get('/api/favorites', headers=self.headers)
        data = json.loads(check_resp.data)
        self.assertEqual(len(data['favorites']), 0)

if __name__ == '__main__':
    unittest.main()
