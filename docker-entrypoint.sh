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
app = create_app()
with app.app_context():
    db.create_all()
    print('✓ 数据库表创建完成')
"

echo "导入种子数据..."
python seed_all_data.py

echo "启动 Flask 应用..."
exec python run.py
