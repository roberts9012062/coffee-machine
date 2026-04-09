import os
import sys

# Add backend to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import create_app
from models.product import Product

app = create_app()

def verify_images():
    with app.app_context():
        products = Product.query.all()
        for p in products:
            print(f"Product {p.id} images: {p.images}")

if __name__ == '__main__':
    verify_images()
