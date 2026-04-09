import unittest
from unittest.mock import patch, MagicMock
from app import create_app, db
from models.system_config import SystemConfig
from models.user import User
from utils.email_sender import send_email

class TestEmailFlow(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.app.config['JWT_SECRET_KEY'] = 'test-secret'
        self.client = self.app.test_client()
        
        self.app_context = self.app.app_context()
        self.app_context.push()
        db.create_all()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_send_email_no_config(self):
        """测试未配置SMTP时发送邮件"""
        # 确保数据库为空
        SystemConfig.query.delete()
        db.session.commit()
        
        success, msg = send_email('test@example.com', 'Subject', 'Body')
        self.assertFalse(success)
        self.assertIn('未配置', msg)

    @patch('utils.email_sender.smtplib.SMTP')
    def test_send_email_tls_success(self, mock_smtp):
        """测试配置正确时发送邮件 (Port 587 - STARTTLS)"""
        # 插入配置
        configs = [
            SystemConfig(key='smtp_host', value='smtp.test.com'),
            SystemConfig(key='smtp_port', value='587'),
            SystemConfig(key='smtp_user', value='user@test.com'),
            SystemConfig(key='smtp_password', value='password'),
            SystemConfig(key='smtp_from_name', value='Test Admin')
        ]
        
        with patch('utils.email_sender.decrypt_value', side_effect=lambda x: x):
            for c in configs:
                db.session.add(c)
            db.session.commit()
            
            instance = mock_smtp.return_value
            instance.sendmail.return_value = {}
            
            success, msg = send_email('test@example.com', 'Subject', 'Body')
            
            self.assertTrue(success)
            self.assertEqual(msg, "Email sent successfully")
            
            mock_smtp.assert_called_with('smtp.test.com', 587)
            instance.starttls.assert_called_once()
            instance.login.assert_called_with('user@test.com', 'password')

    @patch('utils.email_sender.smtplib.SMTP_SSL')
    def test_send_email_ssl_success(self, mock_smtp_ssl):
        """测试配置正确时发送邮件 (Port 465 - SSL)"""
        configs = [
            SystemConfig(key='smtp_host', value='smtp.test.com'),
            SystemConfig(key='smtp_port', value='465'),
            SystemConfig(key='smtp_user', value='user@test.com'),
            SystemConfig(key='smtp_password', value='password'),
            SystemConfig(key='smtp_from_name', value='Test Admin')
        ]
        
        with patch('utils.email_sender.decrypt_value', side_effect=lambda x: x):
            for c in configs:
                db.session.add(c)
            db.session.commit()
            
            instance = mock_smtp_ssl.return_value
            instance.sendmail.return_value = {}
            
            success, msg = send_email('test@example.com', 'Subject', 'Body')
            
            self.assertTrue(success)
            self.assertEqual(msg, "Email sent successfully")
            
            mock_smtp_ssl.assert_called_with('smtp.test.com', 465)
            # SSL does NOT call starttls
            instance.starttls.assert_not_called()
            instance.login.assert_called_with('user@test.com', 'password')

    @patch('controllers.system_controller.send_email')
    def test_api_email_test_endpoint(self, mock_send_email):
        """测试API端点 /api/system/email-test"""
        
        # 创建管理员用户
        admin = User(username='admin', email='admin@test.com', is_admin=True)
        admin.set_password('123456')
        db.session.add(admin)
        db.session.commit()
        
        # 获取 Token
        from flask_jwt_extended import create_access_token
        access_token = create_access_token(identity=str(admin.id))
        headers = {'Authorization': f'Bearer {access_token}'}
        
        # Case 1: Send success
        mock_send_email.return_value = (True, "Success")
        response = self.client.post('/api/system/email-test', 
                                  json={'email': 'test@example.com'},
                                  headers=headers)
        self.assertEqual(response.status_code, 200)
        
        # Case 2: Send fail (config missing)
        mock_send_email.return_value = (False, "SMTP服务器未配置")
        response = self.client.post('/api/system/email-test', 
                                  json={'email': 'test@example.com'},
                                  headers=headers)
        self.assertEqual(response.status_code, 400)
        self.assertIn('未配置', response.get_json()['message'])

if __name__ == '__main__':
    unittest.main()
