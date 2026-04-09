import pytest
import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app import create_app, db
from models.user import User
from models.category import Category
from models.product import Product
from models.order import Order
from models.review import Review

@pytest.fixture(scope='module')
def test_client():
    # 创建测试应用前，先修改环境变量
    import os
    os.environ['DATABASE_URL'] = 'sqlite:///:memory:'
    os.environ['JWT_SECRET_KEY'] = 'test-secret-key'
    
    # 创建测试应用
    app = create_app()
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'  # 使用内存数据库进行测试
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['JWT_SECRET_KEY'] = 'test-secret-key'
    
    # 创建测试客户端
    client = app.test_client()
    
    # 创建应用上下文
    with app.app_context():
        # 创建数据库表
        db.create_all()
        
        # 创建测试数据
        # 创建管理员用户
        admin = User(
            username='admin',
            email='admin@example.com',
            is_admin=True
        )
        admin.set_password('admin')
        db.session.add(admin)
        
        # 创建普通用户
        user = User(
            username='testuser',
            email='test@example.com'
        )
        user.set_password('password')
        db.session.add(user)
        
        # 创建分类
        category = Category(
            name='测试分类',
            description='测试分类描述'
        )
        db.session.add(category)
        
        # 创建商品
        product = Product(
            name='测试商品',
            description='测试商品描述',
            price=99.99,
            stock=10,
            category_id=category.id,
            brand='测试品牌',
            model='测试型号',
            color='测试颜色',
            features=['feature1', 'feature2'],
            images=['image1.jpg', 'image2.jpg']
        )
        db.session.add(product)
        
        # 提交数据
        db.session.commit()
        
        yield client
        
        # 清理数据库
        db.session.remove()
        db.drop_all()

@pytest.fixture(scope='module')
def admin_token(test_client):
    # 管理员登录获取token
    response = test_client.post(
        '/api/users/login',
        json={'username': 'admin', 'password': 'admin'}
    )
    return response.get_json()['access_token']

@pytest.fixture(scope='module')
def user_token(test_client):
    # 普通用户登录获取token
    response = test_client.post(
        '/api/users/login',
        json={'username': 'testuser', 'password': 'password'}
    )
    return response.get_json()['access_token']
