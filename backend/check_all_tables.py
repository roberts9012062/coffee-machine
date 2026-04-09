from app import create_app, db
from sqlalchemy import inspect
import sys

app = create_app()

# 定义所有预期的表
EXPECTED_TABLES = [
    'users',
    'products',
    'categories',
    'orders',
    'order_items',
    'reviews',
    'review_likes',
    'favorites',
    'carts',
    'cart_items',
    'menus',
    'ads',
    'featured_products',
    'sections',
    'section_items',
    'system_configs',
    'quick_links',
    'pages',
    'themes',
    'theme_versions',
    'email_templates',
    'email_verifications',
    'operation_logs'
]

def check_all_tables():
    with app.app_context():
        inspector = inspect(db.engine)
        existing_tables = inspector.get_table_names()
        
        print("=" * 60)
        print("数据库表检查报告")
        print("=" * 60)
        print(f"\n数据库连接: {db.engine.url}")
        print(f"\n实际存在的表数量: {len(existing_tables)}")
        print(f"预期需要的表数量: {len(EXPECTED_TABLES)}")
        
        # 找出缺失的表
        missing_tables = [t for t in EXPECTED_TABLES if t not in existing_tables]
        
        # 找出多余的表
        extra_tables = [t for t in existing_tables if t not in EXPECTED_TABLES and not t.startswith('alembic')]
        
        print("\n" + "-" * 60)
        print("表存在状态:")
        print("-" * 60)
        
        for table in EXPECTED_TABLES:
            status = "✓ 存在" if table in existing_tables else "✗ 缺失"
            print(f"{status:10} | {table}")
        
        if missing_tables:
            print("\n" + "!" * 60)
            print(f"警告: 发现 {len(missing_tables)} 个缺失的表!")
            print("!" * 60)
            for table in missing_tables:
                print(f"  - {table}")
        else:
            print("\n✓ 所有预期的表都存在!")
        
        if extra_tables:
            print("\n" + "-" * 60)
            print(f"额外的表 (不在预期列表中):")
            print("-" * 60)
            for table in extra_tables:
                print(f"  - {table}")
        
        print("\n" + "=" * 60)
        
        return missing_tables, extra_tables, existing_tables

if __name__ == '__main__':
    try:
        missing, extra, existing = check_all_tables()
        if missing:
            sys.exit(1)
        else:
            sys.exit(0)
    except Exception as e:
        print(f"\n错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(2)
