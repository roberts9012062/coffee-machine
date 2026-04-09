import os
import sys
import random

# Add backend to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from models.product import Product

app = create_app()

def update_product_images():
    with app.app_context():
        try:
            products = Product.query.all()
            print(f"Found {len(products)} products. Starting update...")
            
            updated_count = 0
            for p in products:
                # Use product ID as seed for consistency
                # Create 4 images for each product to support carousel
                # All following the requested dimensions 390x350
                new_images = [
                    f"https://picsum.photos/390/350?random={p.id}",
                    f"https://picsum.photos/390/350?random={p.id + 1000}",
                    f"https://picsum.photos/390/350?random={p.id + 2000}",
                    f"https://picsum.photos/390/350?random={p.id + 3000}"
                ]
                
                p.images = new_images
                updated_count += 1
                print(f"Updated Product ID {p.id}: {p.name}")
                
            db.session.commit()
            print(f"Successfully updated images for {updated_count} products.")
            
        except Exception as e:
            db.session.rollback()
            print(f"Error updating product images: {e}")

if __name__ == '__main__':
    update_product_images()
