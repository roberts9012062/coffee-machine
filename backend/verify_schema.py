"""
数据库表结构验证脚本
验证实际数据库表结构是否与 Flask-SQLAlchemy 模型定义一致
"""
from app import create_app, db
from sqlalchemy import inspect
import sys

app = create_app()

def get_all_models():
    """获取所有已注册的模型"""
    return [
        ('users', 'User'),
        ('categories', 'Category'),
        ('products', 'Product'),
        ('orders', 'Order'),
        ('order_items', 'OrderItem'),
        ('reviews', 'Review'),
        ('review_likes', 'ReviewLike'),
        ('favorites', 'Favorite'),
        ('carts', 'Cart'),
        ('cart_items', 'CartItem'),
        ('ads', 'Ad'),
        ('featured_products', 'FeaturedProduct'),
        ('menus', 'Menu'),
        ('quick_links', 'QuickLink'),
        ('pages', 'Page'),
        ('sections', 'Section'),
        ('section_items', 'SectionItem'),
        ('system_configs', 'SystemConfig'),
        ('email_templates', 'EmailTemplate'),
        ('email_verifications', 'EmailVerification'),
        ('themes', 'Theme'),
        ('theme_versions', 'ThemeVersion'),
        ('operation_logs', 'OperationLog')
    ]

def verify_tables():
    """验证所有表是否存在"""
    with app.app_context():
        inspector = inspect(db.engine)
        existing_tables = inspector.get_table_names()
        
        print("=" * 60)
        print("数据库表结构验证报告")
        print("=" * 60)
        print(f"\n数据库连接: {db.engine.url}")
        print(f"已发现表数量: {len(existing_tables)}\n")
        
        models = get_all_models()
        missing_tables = []
        existing_model_tables = []
        
        print("1. 表存在性检查:")
        print("-" * 60)
        
        for table_name, model_name in models:
            if table_name in existing_tables:
                existing_model_tables.append(table_name)
                print(f"✓ {table_name:30} ({model_name})")
            else:
                missing_tables.append((table_name, model_name))
                print(f"✗ {table_name:30} ({model_name}) - 缺失")
        
        # 检查额外的表
        extra_tables = set(existing_tables) - set([t for t, _ in models])
        
        if extra_tables:
            print("\n2. 额外的表（未在模型中定义）:")
            print("-" * 60)
            for table in sorted(extra_tables):
                print(f"  - {table}")
        
        # 表字段详细检查
        print("\n3. 表字段详细检查:")
        print("-" * 60)
        
        for table_name in sorted(existing_model_tables):
            columns = inspector.get_columns(table_name)
            indexes = inspector.get_indexes(table_name)
            foreign_keys = inspector.get_foreign_keys(table_name)
            
            print(f"\n表: {table_name}")
            print(f"  字段数: {len(columns)}")
            print(f"  索引数: {len(indexes)}")
            print(f"  外键数: {len(foreign_keys)}")
            
            # 显示关键字段
            key_fields = [col['name'] for col in columns[:5]]
            print(f"  主要字段: {', '.join(key_fields)}")
        
        # 总结
        print("\n" + "=" * 60)
        print("验证总结:")
        print("=" * 60)
        print(f"预期表数量: {len(models)}")
        print(f"实际表数量: {len(existing_tables)}")
        print(f"模型表存在: {len(existing_model_tables)}")
        print(f"缺失的表: {len(missing_tables)}")
        print(f"额外的表: {len(extra_tables)}")
        
        if missing_tables:
            print("\n缺失的表列表:")
            for table_name, model_name in missing_tables:
                print(f"  - {table_name} ({model_name})")
            print("\n建议: 运行 backend/config/init_db.py 创建缺失的表")
            return False
        else:
            print("\n✅ 所有模型表均已创建！")
            return True

def verify_indexes():
    """验证索引是否创建"""
    with app.app_context():
        inspector = inspect(db.engine)
        
        print("\n" + "=" * 60)
        print("索引验证:")
        print("=" * 60)
        
        important_indexes = {
            'products': ['idx_products_category_id', 'idx_products_is_active'],
            'orders': ['idx_orders_user_id', 'idx_orders_status'],
            'reviews': ['idx_reviews_product_id', 'idx_reviews_user_id'],
            'favorites': ['idx_favorites_user_id', 'idx_favorites_product_id'],
            'cart_items': ['idx_cart_items_cart_id', 'idx_cart_items_product_id'],
            'menus': ['idx_menus_parent_id', 'idx_menus_is_active'],
            'section_items': ['idx_section_items_section_id', 'idx_section_items_product_id']
        }
        
        for table_name, expected_indexes in important_indexes.items():
            if inspector.has_table(table_name):
                indexes = inspector.get_indexes(table_name)
                index_names = [idx['name'] for idx in indexes]
                
                print(f"\n表: {table_name}")
                for expected_idx in expected_indexes:
                    if expected_idx in index_names:
                        print(f"  ✓ {expected_idx}")
                    else:
                        print(f"  ✗ {expected_idx} - 缺失")

if __name__ == '__main__':
    try:
        tables_ok = verify_tables()
        verify_indexes()
        
        if tables_ok:
            print("\n" + "=" * 60)
            print("✅ 数据库结构验证通过！")
            print("=" * 60)
            sys.exit(0)
        else:
            print("\n" + "=" * 60)
            print("⚠️  数据库结构需要修复")
            print("=" * 60)
            sys.exit(1)
            
    except Exception as e:
        print(f"\n❌ 验证过程出错: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
