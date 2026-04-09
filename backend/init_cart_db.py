from app import create_app, db
from models.cart import Cart, CartItem

app = create_app()

def init_cart_db():
    with app.app_context():
        # Ensure tables exist
        db.create_all()
        print("Cart tables initialized successfully.")

if __name__ == '__main__':
    init_cart_db()
