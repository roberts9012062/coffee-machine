from flask import Flask, send_from_directory, send_file
from flask_sqlalchemy import SQLAlchemy
from flask_restful import Api
from flask_jwt_extended import JWTManager
from flask_migrate import Migrate
from flask_cors import CORS
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 初始化SQLAlchemy实例
db = SQLAlchemy()
# 初始化JWT实例
jwt = JWTManager()
# 初始化Migrate实例
migrate = Migrate()

# 创建Flask应用实例
def create_app(test_config=None):
    app = Flask(__name__)
    
    # 配置应用
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your-secret-key')
    
    if test_config:
        # 加载测试配置
        app.config.update(test_config)
    else:
        # 加载正常配置
        db_url = os.getenv('DATABASE_URL')
        if not db_url:
            raise RuntimeError('DATABASE_URL environment variable is required. Set it before starting the app.')
        app.config['SQLALCHEMY_DATABASE_URI'] = db_url
        
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5MB 上传限制
    app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'jwt-secret-key')
    app.config['JWT_ACCESS_TOKEN_EXPIRES'] = 3600  # 1小时过期
    
    # 配置CORS，允许所有前端访问
    CORS(app, origins=['http://localhost:3000', 'http://localhost:3001', 'http://localhost:3003'], supports_credentials=True)
    
    # 初始化扩展
    db.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)
    
    # 创建API实例
    api = Api(app)
    
    # 导入并注册蓝图
    from controllers.user_controller import user_bp
    from controllers.product_controller import product_bp
    from controllers.order_controller import order_bp
    from controllers.category_controller import category_bp
    from controllers.review_controller import review_bp
    from controllers.upload_controller import upload_bp
    from controllers.menu_controller import menu_bp
    from controllers.ad_controller import ad_bp
    from controllers.featured_controller import featured_bp
    from controllers.section_controller import section_bp
    from controllers.system_controller import system_bp
    from controllers.favorite_controller import favorite_bp
    from controllers.quick_link_controller import quick_link_bp
    from controllers.page_controller import page_bp
    from controllers.cart_controller import cart_bp
    from controllers.theme_controller import theme_bp
    
    app.register_blueprint(user_bp, url_prefix='/api/users')
    app.register_blueprint(product_bp, url_prefix='/api/products')
    app.register_blueprint(order_bp, url_prefix='/api/orders')
    app.register_blueprint(category_bp, url_prefix='/api/categories')
    app.register_blueprint(review_bp, url_prefix='/api/reviews')
    app.register_blueprint(upload_bp, url_prefix='/uploads')
    app.register_blueprint(menu_bp, url_prefix='/api/menus')
    app.register_blueprint(ad_bp, url_prefix='/api/ads')
    app.register_blueprint(featured_bp, url_prefix='/api/featured')
    app.register_blueprint(section_bp, url_prefix='/api/sections') # 上传API和文件服务共用一个前缀，API为POST /uploads, 文件为GET /uploads/<filename>
    app.register_blueprint(system_bp, url_prefix='/api/system')
    app.register_blueprint(favorite_bp, url_prefix='/api/favorites')
    app.register_blueprint(quick_link_bp, url_prefix='/api/quick-links')
    app.register_blueprint(page_bp, url_prefix='/api/pages')
    app.register_blueprint(cart_bp, url_prefix='/api/cart')
    app.register_blueprint(theme_bp, url_prefix='/api/themes')

    
    # 健康检查路由
    @app.route('/api/health')
    def health_check():
        return {'status': 'ok', 'message': 'Coffee Machine Store API is running'}
    
    # 提供前端静态文件服务
    static_folder = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'static')
    
    @app.route('/', defaults={'path': ''})
    @app.route('/<path:path>')
    def serve_frontend(path):
        if path and os.path.exists(os.path.join(static_folder, path)):
            return send_from_directory(static_folder, path)
        else:
            # SPA fallback: 所有未匹配的路由返回 index.html
            return send_file(os.path.join(static_folder, 'index.html'))
    
    return app