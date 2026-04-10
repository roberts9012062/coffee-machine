#!/bin/bash
set -e

echo "等待数据库就绪..."
until PGPASSWORD=$DB_PASSWORD psql -h "$DB_HOST" -U "$DB_USER" -d "$DB_NAME" -c '\q' 2>/dev/null; do
  echo "数据库未就绪，等待中..."
  sleep 2
done

echo "数据库已就绪！"

echo "创建数据库表结构..."
python -c "
from app import create_app, db
from models.user import User
app = create_app()
with app.app_context():
    db.create_all()
    
    # 创建管理员账号
    if not User.query.filter_by(username='admin').first():
        admin = User(username='admin', email='admin@coffee.com', is_admin=True)
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        print('✓ 管理员账号创建完成: admin / admin123')
    else:
        print('✓ 管理员账号已存在')
    
    print('✓ 数据库初始化完成')
"

echo "启动 Flask 应用..."
exec python run.py
