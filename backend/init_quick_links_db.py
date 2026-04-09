from app import create_app, db
from models.quick_link import QuickLink

app = create_app()

def init_quick_links():
    with app.app_context():
        # Check if table exists (should be created by create_all or migration, but let's ensure)
        db.create_all()
        
        if QuickLink.query.first():
            print("Quick links already initialized.")
            return

        defaults = [
            {'title': '首页', 'url': '/', 'sort_order': 1},
            {'title': '商品列表', 'url': '/products', 'sort_order': 2},
            {'title': '全自动咖啡机', 'url': '/products?category_id=1', 'sort_order': 3},
            {'title': '胶囊咖啡机', 'url': '/products?category_id=3', 'sort_order': 4},
            {'title': '关于我们', 'url': '/about', 'sort_order': 5},
            {'title': '联系客服', 'url': '/contact', 'sort_order': 6, 'requires_auth': True}
        ]
        
        for item in defaults:
            link = QuickLink(
                title=item['title'],
                url=item['url'],
                sort_order=item['sort_order'],
                requires_auth=item.get('requires_auth', False)
            )
            db.session.add(link)
            
        try:
            db.session.commit()
            print("Quick links initialized successfully.")
        except Exception as e:
            db.session.rollback()
            print(f"Error initializing quick links: {e}")

if __name__ == '__main__':
    init_quick_links()
