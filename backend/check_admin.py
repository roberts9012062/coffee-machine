from app import create_app, db
from models.user import User

app = create_app()

with app.app_context():
    admin = User.query.filter_by(username='admin').first()
    if admin:
        print("=" * 50)
        print("管理员账号信息:")
        print("=" * 50)
        print(f"用户名: {admin.username}")
        print(f"邮箱: {admin.email}")
        print(f"全名: {admin.full_name}")
        print(f"是否管理员: {admin.is_admin}")
        print(f"创建时间: {admin.created_at}")
        print("=" * 50)
        print("\n默认密码: admin")
        print("如需重置密码,请运行: python reset_admin_pwd.py")
        print("=" * 50)
    else:
        print("=" * 50)
        print("未找到管理员账号!")
        print("=" * 50)
        print("\n正在创建管理员账号...")
        
        admin = User(
            username='admin',
            email='admin@example.com',
            full_name='系统管理员',
            is_admin=True
        )
        admin.set_password('admin')
        db.session.add(admin)
        db.session.commit()
        
        print("\n✅ 管理员账号创建成功!")
        print("=" * 50)
        print("登录信息:")
        print("用户名: admin")
        print("密码: admin")
        print("=" * 50)
