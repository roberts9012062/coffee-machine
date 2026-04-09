from app import create_app, db
from models.menu import Menu

app = create_app()

with app.app_context():
    # This will create the menus table if it doesn't exist
    # It won't affect existing tables
    db.create_all()
    print("Database tables updated.")
    
    # Initialize some default menus if empty
    if Menu.query.count() == 0:
        print("Initializing default menus...")
        menus = [
            Menu(title='首页', url='/', sort_order=1),
            Menu(title='商品列表', url='/products', sort_order=2),
            Menu(title='全自动咖啡机', url='/products?category_id=1', sort_order=3),
            Menu(title='胶囊咖啡机', url='/products?category_id=3', sort_order=4)
        ]
        db.session.add_all(menus)
        db.session.commit()
        print("Default menus added.")
