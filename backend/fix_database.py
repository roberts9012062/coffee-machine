"""
完整的数据库修复脚本
补全所有缺失的表并确保表结构与模型定义一致
"""
from app import create_app, db
from sqlalchemy import inspect

# 导入所有模型以确保它们被注册
from models.user import User
from models.product import Product
from models.category import Category
from models.order import Order, OrderItem
from models.review import Review, ReviewLike
from models.favorite import Favorite
from models.cart import Cart, CartItem
from models.menu import Menu
from models.ad import Ad
from models.featured_product import FeaturedProduct
from models.section import Section, SectionItem
from models.system_config import SystemConfig
from models.quick_link import QuickLink
from models.page import Page
from models.theme import Theme
from models.theme_version import ThemeVersion
from models.email_template import EmailTemplate
from models.email_verification import EmailVerification
from models.operation_log import OperationLog

app = create_app()

def get_existing_tables():
    """获取数据库中已存在的表"""
    with app.app_context():
        inspector = inspect(db.engine)
        return set(inspector.get_table_names())

def create_missing_tables():
    """创建所有缺失的表"""
    with app.app_context():
        print("开始修复数据库...")
        print("=" * 60)
        
        # 获取现有表
        existing_tables = get_existing_tables()
        print(f"当前存在的表: {len(existing_tables)} 个")
        print(f"表列表: {sorted(existing_tables)}\n")
        
        # 创建所有表(只会创建不存在的表)
        print("正在创建缺失的表...")
        db.create_all()
        
        # 再次检查
        new_tables = get_existing_tables()
        created_tables = new_tables - existing_tables
        
        print("\n" + "=" * 60)
        print("修复完成!")
        print("=" * 60)
        print(f"新创建的表数量: {len(created_tables)}")
        
        if created_tables:
            print("\n新创建的表:")
            for table in sorted(created_tables):
                print(f"  ✓ {table}")
        
        print(f"\n当前总表数: {len(new_tables)}")
        print("\n所有表列表:")
        for table in sorted(new_tables):
            print(f"  - {table}")
        
        return created_tables

def verify_tables():
    """验证所有必需的表是否存在"""
    expected_tables = {
        'users', 'products', 'categories', 'orders', 'order_items',
        'reviews', 'review_likes', 'favorites', 'carts', 'cart_items',
        'menus', 'ads', 'featured_products', 'sections', 'section_items',
        'system_configs', 'quick_links', 'pages', 'themes', 'theme_versions',
        'email_templates', 'email_verifications', 'operation_logs'
    }
    
    with app.app_context():
        existing_tables = get_existing_tables()
        missing_tables = expected_tables - existing_tables
        
        print("\n" + "=" * 60)
        print("表验证结果")
        print("=" * 60)
        
        if missing_tables:
            print(f"\n⚠ 仍然缺失 {len(missing_tables)} 个表:")
            for table in sorted(missing_tables):
                print(f"  ✗ {table}")
            return False
        else:
            print("\n✓ 所有必需的表都已存在!")
            return True

if __name__ == '__main__':
    try:
        print("\n" + "=" * 60)
        print("数据库修复工具")
        print("=" * 60 + "\n")
        
        # 创建缺失的表
        created = create_missing_tables()
        
        # 验证结果
        success = verify_tables()
        
        if success:
            print("\n✅ 数据库修复成功!")
        else:
            print("\n❌ 数据库修复失败,仍有表缺失!")
            exit(1)
            
    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()
        exit(2)
