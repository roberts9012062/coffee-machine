"""
添加 featured_products 表的 is_active 字段
"""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app, db
from sqlalchemy import text
import sqlite3

def update_featured_schema():
    """为 featured_products 表添加 is_active 字段"""
    app = create_app()
    with app.app_context():
        try:
            # 获取数据库路径
            db_uri = app.config['SQLALCHEMY_DATABASE_URI']
            
            # 判断是 SQLite 还是 PostgreSQL
            if 'sqlite' in db_uri:
                db_path = db_uri.replace('sqlite:///', '')
                conn = sqlite3.connect(db_path)
                cursor = conn.cursor()
                
                # 检查 is_active 列是否已存在
                cursor.execute("PRAGMA table_info(featured_products)")
                columns = [column[1] for column in cursor.fetchall()]
                
                if 'is_active' not in columns:
                    print("正在添加 is_active 字段...")
                    cursor.execute("""
                        ALTER TABLE featured_products 
                        ADD COLUMN is_active BOOLEAN DEFAULT 1
                    """)
                    conn.commit()
                    print("✓ is_active 字段已添加")
                    
                    # 将所有现有记录的 is_active 设置为 True
                    cursor.execute("UPDATE featured_products SET is_active = 1")
                    conn.commit()
                    print("✓ 已将所有现有记录的 is_active 设置为启用")
                else:
                    print("✓ is_active 字段已存在，跳过")
                
                conn.close()
            else:
                # PostgreSQL
                print("正在检查 PostgreSQL 数据库...")
                # 检查列是否存在
                result = db.session.execute(text("""
                    SELECT column_name 
                    FROM information_schema.columns 
                    WHERE table_name='featured_products' AND column_name='is_active'
                """))
                
                if result.fetchone() is None:
                    print("正在添加 is_active 字段...")
                    db.session.execute(text("""
                        ALTER TABLE featured_products 
                        ADD COLUMN is_active BOOLEAN DEFAULT true
                    """))
                    db.session.commit()
                    print("✓ is_active 字段已添加")
                    
                    # 将所有现有记录的 is_active 设置为 True
                    db.session.execute(text("UPDATE featured_products SET is_active = true"))
                    db.session.commit()
                    print("✓ 已将所有现有记录的 is_active 设置为启用")
                else:
                    print("✓ is_active 字段已存在，跳过")
            
            print("\n数据库架构更新完成！")
            
        except Exception as e:
            print(f"更新失败: {str(e)}")
            import traceback
            traceback.print_exc()

if __name__ == '__main__':
    update_featured_schema()
