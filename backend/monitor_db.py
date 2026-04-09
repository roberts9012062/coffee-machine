import os
import sys
from datetime import datetime
import logging

# Add backend to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from sqlalchemy import inspect, text
from models.user import User
from models.product import Product

# Configure logging
logging.basicConfig(
    filename='db_monitor.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

app = create_app()

def monitor_db():
    try:
        with app.app_context():
            # 1. Check Connectivity
            db.session.execute(text('SELECT 1'))
            logging.info("Database connectivity check: OK")

            # 2. Check Critical Tables
            inspector = inspect(db.engine)
            tables = inspector.get_table_names()
            critical_tables = ['users', 'products', 'orders']
            missing = [t for t in critical_tables if t not in tables]
            
            if missing:
                logging.error(f"CRITICAL: Missing tables: {missing}")
                print(f"CRITICAL: Missing tables: {missing}")
                return False
            else:
                logging.info("Critical tables check: OK")

            # 3. Check Data Counts (Sanity Check)
            user_count = User.query.count()
            product_count = Product.query.count()
            
            if user_count == 0:
                logging.warning("WARNING: User table is empty!")
            else:
                logging.info(f"User count: {user_count}")

            if product_count == 0:
                logging.warning("WARNING: Product table is empty!")
            else:
                logging.info(f"Product count: {product_count}")

            print("Database monitor check passed.")
            return True

    except Exception as e:
        logging.error(f"Database monitor failed: {str(e)}")
        print(f"Database monitor failed: {str(e)}")
        return False

if __name__ == '__main__':
    monitor_db()
