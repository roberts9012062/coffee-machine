from app import create_app, db
from models.system_config import SystemConfig

app = create_app()

def init_website_config():
    with app.app_context():
        defaults = {
            'site_name': '咖啡机商城',
            'site_description': '专业的咖啡机销售平台，为您提供高品质的咖啡机产品和优质的服务。',
            'site_keywords': '咖啡机, 意式咖啡机, 胶囊咖啡机, 磨豆机',
            'site_copyright': '© 2025 咖啡机商城. 保留所有权利.',
            'site_icp': '京ICP备12345678号',
            'seo_title': '{page} - {site}',
            'site_logo': '',
            'site_favicon': '',
            'default_share_image': ''
        }
        
        for key, value in defaults.items():
            config = SystemConfig.query.filter_by(key=key).first()
            if not config:
                print(f"Adding default config: {key}")
                db.session.add(SystemConfig(key=key, value=value))
            else:
                print(f"Config exists: {key}")
                
        try:
            db.session.commit()
            print("Website config initialized.")
        except Exception as e:
            db.session.rollback()
            print(f"Error initializing config: {e}")

if __name__ == '__main__':
    init_website_config()
