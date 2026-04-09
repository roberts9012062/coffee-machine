import unittest
import json
import sys
import os
from flask_jwt_extended import create_access_token

# Add backend to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app, db
from models.user import User
from models.email_template import EmailTemplate

class TestEmailTemplate(unittest.TestCase):
    def setUp(self):
        self.app = create_app(test_config={
            'TESTING': True,
            'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:'
        })
        self.client = self.app.test_client()
        
        with self.app.app_context():
            # Only create necessary tables to avoid SQLite ARRAY type issues in Product model
            User.__table__.create(db.engine)
            EmailTemplate.__table__.create(db.engine)
            
            # Create admin user
            self.admin = User(username='admin', email='admin@example.com', is_admin=True)
            self.admin.set_password('admin')
            db.session.add(self.admin)
            
            # Create normal user
            self.user = User(username='user', email='user@example.com', is_admin=False)
            self.user.set_password('user')
            db.session.add(self.user)
            
            db.session.commit()
            
            self.admin_token = create_access_token(identity=str(self.admin.id))
            self.admin_headers = {'Authorization': f'Bearer {self.admin_token}'}
            
            self.user_token = create_access_token(identity=str(self.user.id))
            self.user_headers = {'Authorization': f'Bearer {self.user_token}'}

    def tearDown(self):
        with self.app.app_context():
            db.session.remove()
            # Drop specific tables
            EmailTemplate.__table__.drop(db.engine)
            User.__table__.drop(db.engine)

    def test_create_template_success(self):
        data = {
            'template_key': 'test_template',
            'name': 'Test Template',
            'subject': 'Test Subject',
            'body_html': '<p>Test Body</p>'
        }
        response = self.client.post('/api/system/email-templates', json=data, headers=self.admin_headers)
        self.assertEqual(response.status_code, 201)
        self.assertIn('template', response.json)
        self.assertEqual(response.json['template']['template_key'], 'test_template')

    def test_create_template_duplicate(self):
        data = {
            'template_key': 'test_template',
            'name': 'Test Template',
            'subject': 'Test Subject',
            'body_html': '<p>Test Body</p>'
        }
        self.client.post('/api/system/email-templates', json=data, headers=self.admin_headers)
        
        # Try creating again
        response = self.client.post('/api/system/email-templates', json=data, headers=self.admin_headers)
        self.assertEqual(response.status_code, 400)
        self.assertIn('已存在', response.json['message'])

    def test_create_template_permission(self):
        data = {
            'template_key': 'test_template',
            'name': 'Test Template',
            'subject': 'Test Subject',
            'body_html': '<p>Test Body</p>'
        }
        response = self.client.post('/api/system/email-templates', json=data, headers=self.user_headers)
        self.assertEqual(response.status_code, 403)

    def test_get_templates(self):
        # Create one first
        data = {
            'template_key': 'test_template',
            'name': 'Test Template',
            'subject': 'Test Subject',
            'body_html': '<p>Test Body</p>'
        }
        self.client.post('/api/system/email-templates', json=data, headers=self.admin_headers)
        
        response = self.client.get('/api/system/email-templates', headers=self.admin_headers)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json), 1)

    def test_update_template(self):
        # Create one first
        with self.app.app_context():
            t = EmailTemplate(template_key='update_test', name='Update Test', subject='Old Subject', body_html='Old Body')
            db.session.add(t)
            db.session.commit()
            t_id = t.id
            
        data = {
            'subject': 'New Subject',
            'body_html': 'New Body'
        }
        response = self.client.put(f'/api/system/email-templates/{t_id}', json=data, headers=self.admin_headers)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json['template']['subject'], 'New Subject')

if __name__ == '__main__':
    unittest.main()
