from app import create_app, db
from models.user import User

app = create_app()
app.app_context().push()

admin = User.query.filter_by(is_admin=True).first()
if admin:
    print(f'Admin email: {admin.email}')
    print(f'Admin username: {admin.username}')
else:
    print('No admin found')
