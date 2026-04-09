from app import create_app, db
from models.theme import Theme

app = create_app()

def init_theme_table():
    with app.app_context():
        # Create tables if they don't exist
        db.create_all()
        print("Database tables created.")

if __name__ == '__main__':
    init_theme_table()
