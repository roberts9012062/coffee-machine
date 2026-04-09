from app import create_app, db
from sqlalchemy import text

app = create_app()

def update_schema():
    with app.app_context():
        try:
            # Check if scope column exists
            result = db.session.execute(text("SELECT column_name FROM information_schema.columns WHERE table_name='themes' AND column_name='scope'"))
            if not result.fetchone():
                print("Adding scope column to themes table...")
                db.session.execute(text("ALTER TABLE themes ADD COLUMN scope VARCHAR(50) DEFAULT 'global'"))
                db.session.commit()
                print("Column added successfully.")
            else:
                print("Scope column already exists.")
        except Exception as e:
            print(f"Error updating schema: {e}")
            db.session.rollback()

if __name__ == '__main__':
    update_schema()
