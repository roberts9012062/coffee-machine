from app import create_app, db
from sqlalchemy import text

app = create_app()

with app.app_context():
    # Use raw SQL to add columns if they don't exist
    # This is a workaround since we don't have flask-migrate setup
    try:
        with db.engine.connect() as conn:
            conn.execute(text("ALTER TABLE section_items ADD COLUMN IF NOT EXISTS is_active BOOLEAN DEFAULT TRUE;"))
            conn.execute(text("ALTER TABLE section_items ADD COLUMN IF NOT EXISTS start_time TIMESTAMP;"))
            conn.execute(text("ALTER TABLE section_items ADD COLUMN IF NOT EXISTS end_time TIMESTAMP;"))
            conn.commit()
            print("Successfully updated section_items table.")
    except Exception as e:
        print(f"Error updating table: {e}")
