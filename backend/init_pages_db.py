from app import create_app, db
from models.page import Page

app = create_app()

def init_pages_db():
    with app.app_context():
        # Ensure tables exist
        db.create_all()
        
        # Check if we have any pages
        if Page.query.first():
            print("Pages table already initialized.")
            return
            
        # Add a sample page
        page = Page(
            title='关于我们',
            slug='about',
            content='<h2>关于我们</h2><p>我们是一家专注于高品质咖啡机销售的商城。</p>',
            is_active=True,
            requires_auth=False
        )
        db.session.add(page)
        
        try:
            db.session.commit()
            print("Pages initialized successfully.")
        except Exception as e:
            db.session.rollback()
            print(f"Error initializing pages: {e}")

if __name__ == '__main__':
    init_pages_db()
