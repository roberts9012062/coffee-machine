import os
import sys

# Add backend to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from models.user import User

app = create_app()

def reset_admin_password():
    with app.app_context():
        user = User.query.filter_by(username='admin').first()
        if user:
            print(f"Found admin user: {user.username}")
            user.set_password('admin')
            try:
                db.session.commit()
                print("Password reset to 'admin' successfully.")
            except Exception as e:
                db.session.rollback()
                print(f"Error resetting password: {e}")
        else:
            print("Admin user not found. Creating one...")
            try:
                new_admin = User(
                    username='admin',
                    email='admin@example.com',
                    full_name='Administrator',
                    is_admin=True
                )
                new_admin.set_password('admin')
                db.session.add(new_admin)
                db.session.commit()
                print("Admin user created with password 'admin'.")
            except Exception as e:
                db.session.rollback()
                print(f"Error creating admin: {e}")

if __name__ == '__main__':
    reset_admin_password()
