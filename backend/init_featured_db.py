from app import create_app, db
from models.featured_product import FeaturedProduct
from models.product import Product

app = create_app()

with app.app_context():
    # Create tables
    db.create_all()
    print("Database tables updated.")
    
    # Add default featured products if empty
    if FeaturedProduct.query.count() == 0:
        print("Initializing default featured products...")
        products = Product.query.limit(4).all()
        for i, p in enumerate(products):
            fp = FeaturedProduct(product_id=p.id, sort_order=i)
            db.session.add(fp)
        
        try:
            db.session.commit()
            print(f"Added {len(products)} featured products.")
        except Exception as e:
            db.session.rollback()
            print(f"Error adding featured products: {e}")
    else:
        print("Featured products already exist.")
