from app import create_app, db
from models.user import User
from models.product import Product
from models.order import Order
from models.ad import Ad
from models.featured_product import FeaturedProduct
from models.menu import Menu
from models.section import Section
from sqlalchemy import inspect

app = create_app()

def check_db_status():
    with app.app_context():
        inspector = inspect(db.engine)
        tables = inspector.get_table_names()
        print(f"Tables found: {tables}")
        
        expected_tables = ['users', 'products', 'orders', 'ads', 'featured_products', 'menus', 'sections']
        missing_tables = [t for t in expected_tables if t not in tables]
        
        if missing_tables:
            print(f"ERROR: Missing tables: {missing_tables}")
        else:
            print("All core tables present.")
            
        # Check counts
        if 'users' in tables:
            print(f"User count: {User.query.count()}")
        if 'products' in tables:
            print(f"Product count: {Product.query.count()}")
        if 'orders' in tables:
            print(f"Order count: {Order.query.count()}")
        if 'ads' in tables:
            print(f"Ad count: {Ad.query.count()}")
        if 'featured_products' in tables:
            print(f"Featured Product count: {FeaturedProduct.query.count()}")
        if 'menus' in tables:
            print(f"Menu count: {Menu.query.count()}")
        if 'sections' in tables:
            print(f"Section count: {Section.query.count()}")

if __name__ == '__main__':
    check_db_status()
