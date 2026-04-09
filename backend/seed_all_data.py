"""
种子数据初始化脚本
为所有新创建的表添加初始数据
"""
from app import create_app, db
from models.menu import Menu
from models.ad import Ad
from models.system_config import SystemConfig
from models.quick_link import QuickLink
from models.page import Page
from models.section import Section
from models.theme import Theme
from models.email_template import EmailTemplate
from datetime import datetime
import json

app = create_app()

def init_menus():
    """初始化菜单数据"""
    with app.app_context():
        if Menu.query.count() > 0:
            print("菜单数据已存在，跳过...")
            return
        
        menus = [
            {'title': '首页', 'url': '/', 'icon': 'home', 'sort_order': 1, 'is_active': True, 'requires_auth': False},
            {'title': '产品列表', 'url': '/products', 'icon': 'shopping-bag', 'sort_order': 2, 'is_active': True, 'requires_auth': False},
            {'title': '购物车', 'url': '/cart', 'icon': 'shopping-cart', 'sort_order': 3, 'is_active': True, 'requires_auth': True},
            {'title': '我的收藏', 'url': '/favorites', 'icon': 'heart', 'sort_order': 4, 'is_active': True, 'requires_auth': True},
            {'title': '我的订单', 'url': '/orders', 'icon': 'list', 'sort_order': 5, 'is_active': True, 'requires_auth': True},
            {'title': '个人中心', 'url': '/profile', 'icon': 'user', 'sort_order': 6, 'is_active': True, 'requires_auth': True},
        ]
        
        for menu_data in menus:
            menu = Menu(**menu_data)
            db.session.add(menu)
        
        db.session.commit()
        print(f"✓ 已创建 {len(menus)} 个菜单项")

def init_quick_links():
    """初始化快速链接"""
    with app.app_context():
        if QuickLink.query.count() > 0:
            print("快速链接已存在，跳过...")
            return
        
        links = [
            {'title': '帮助中心', 'url': '/page/help', 'icon': 'question-circle', 'sort_order': 1, 'is_active': True, 'requires_auth': False},
            {'title': '关于我们', 'url': '/page/about', 'icon': 'info-circle', 'sort_order': 2, 'is_active': True, 'requires_auth': False},
            {'title': '联系我们', 'url': '/page/contact', 'icon': 'phone', 'sort_order': 3, 'is_active': True, 'requires_auth': False},
            {'title': '售后服务', 'url': '/page/service', 'icon': 'customer-service', 'sort_order': 4, 'is_active': True, 'requires_auth': False},
        ]
        
        for link_data in links:
            link = QuickLink(**link_data)
            db.session.add(link)
        
        db.session.commit()
        print(f"✓ 已创建 {len(links)} 个快速链接")

def init_pages():
    """初始化页面内容"""
    with app.app_context():
        if Page.query.count() > 0:
            print("页面内容已存在，跳过...")
            return
        
        pages = [
            {
                'title': '帮助中心',
                'slug': 'help',
                'content': '<h1>帮助中心</h1><p>这里是帮助中心的内容...</p>',
                'is_active': True,
                'requires_auth': False
            },
            {
                'title': '关于我们',
                'slug': 'about',
                'content': '<h1>关于我们</h1><p>欢迎来到咖啡机商城...</p>',
                'is_active': True,
                'requires_auth': False
            },
            {
                'title': '联系我们',
                'slug': 'contact',
                'content': '<h1>联系我们</h1><p>联系电话: 400-123-4567</p>',
                'is_active': True,
                'requires_auth': False
            },
            {
                'title': '售后服务',
                'slug': 'service',
                'content': '<h1>售后服务</h1><p>我们提供完善的售后服务...</p>',
                'is_active': True,
                'requires_auth': False
            },
        ]
        
        for page_data in pages:
            page = Page(**page_data)
            db.session.add(page)
        
        db.session.commit()
        print(f"✓ 已创建 {len(pages)} 个页面")

def init_sections():
    """初始化首页版块"""
    with app.app_context():
        if Section.query.count() > 0:
            print("版块数据已存在，跳过...")
            return
        
        sections = [
            {
                'code': 'hot_recommendation',
                'title': '热门推荐',
                'is_active': True,
                'display_limit': 8,
                'sort_by': 'sort_order',
                'template_type': 'grid'
            },
            {
                'code': 'new_arrival',
                'title': '新品上市',
                'is_active': True,
                'display_limit': 8,
                'sort_by': 'newest',
                'template_type': 'carousel'
            },
            {
                'code': 'best_seller',
                'title': '畅销产品',
                'is_active': True,
                'display_limit': 6,
                'sort_by': 'click_count',
                'template_type': 'grid'
            },
        ]
        
        for section_data in sections:
            section = Section(**section_data)
            db.session.add(section)
        
        db.session.commit()
        print(f"✓ 已创建 {len(sections)} 个版块")

def init_system_configs():
    """初始化系统配置"""
    with app.app_context():
        if SystemConfig.query.count() > 0:
            print("系统配置已存在，跳过...")
            return
        
        configs = [
            {'key': 'site_name', 'value': '咖啡机商城', 'description': '网站名称'},
            {'key': 'site_description', 'value': '专业的咖啡机销售平台', 'description': '网站描述'},
            {'key': 'contact_email', 'value': 'support@example.com', 'description': '联系邮箱'},
            {'key': 'contact_phone', 'value': '400-123-4567', 'description': '联系电话'},
            {'key': 'items_per_page', 'value': '12', 'description': '每页显示商品数'},
            {'key': 'enable_registration', 'value': 'true', 'description': '是否开放注册'},
            {'key': 'enable_reviews', 'value': 'true', 'description': '是否开放评论'},
            {'key': 'shipping_fee', 'value': '0', 'description': '运费(0为免运费)'},
        ]
        
        for config_data in configs:
            config = SystemConfig(**config_data)
            db.session.add(config)
        
        db.session.commit()
        print(f"✓ 已创建 {len(configs)} 个系统配置")

def init_themes():
    """初始化主题配置"""
    with app.app_context():
        if Theme.query.count() > 0:
            print("主题配置已存在，跳过...")
            return
        
        default_theme_vars = {
            'primary-color': '#1890ff',
            'success-color': '#52c41a',
            'warning-color': '#faad14',
            'error-color': '#f5222d',
            'font-size-base': '14px',
            'border-radius-base': '4px',
            'heading-color': 'rgba(0, 0, 0, 0.85)',
            'text-color': 'rgba(0, 0, 0, 0.65)',
            'text-color-secondary': 'rgba(0, 0, 0, 0.45)',
            'background-color-base': '#f0f2f5',
        }
        
        theme = Theme(
            name='默认主题',
            description='系统默认主题配置',
            variables=json.dumps(default_theme_vars),
            scope='global',
            is_active=True,
            version='1.0.0',
            is_default=True
        )
        db.session.add(theme)
        db.session.commit()
        print("✓ 已创建默认主题配置")

def init_email_templates():
    """初始化邮件模板"""
    with app.app_context():
        if EmailTemplate.query.count() > 0:
            print("邮件模板已存在，跳过...")
            return
        
        templates = [
            {
                'template_key': 'register_verification',
                'name': '注册验证邮件',
                'subject': '欢迎注册咖啡机商城 - 验证码',
                'body_html': '<h2>验证您的邮箱</h2><p>您的验证码是: <strong>{{code}}</strong></p><p>验证码有效期为10分钟。</p>',
                'body_text': '您的验证码是: {{code}}, 有效期为10分钟。'
            },
            {
                'template_key': 'order_confirmation',
                'name': '订单确认邮件',
                'subject': '订单确认 - 咖啡机商城',
                'body_html': '<h2>订单确认</h2><p>感谢您的购买！订单号: {{order_id}}</p>',
                'body_text': '感谢您的购买！订单号: {{order_id}}'
            },
            {
                'template_key': 'password_reset',
                'name': '密码重置邮件',
                'subject': '重置密码 - 咖啡机商城',
                'body_html': '<h2>重置密码</h2><p>点击以下链接重置密码: {{reset_link}}</p>',
                'body_text': '点击以下链接重置密码: {{reset_link}}'
            },
        ]
        
        for template_data in templates:
            template = EmailTemplate(**template_data)
            db.session.add(template)
        
        db.session.commit()
        print(f"✓ 已创建 {len(templates)} 个邮件模板")

def run_all_seeds():
    """执行所有种子数据初始化"""
    print("\n" + "=" * 60)
    print("开始初始化种子数据")
    print("=" * 60 + "\n")
    
    init_menus()
    init_quick_links()
    init_pages()
    init_sections()
    init_system_configs()
    init_themes()
    init_email_templates()
    
    print("\n" + "=" * 60)
    print("✅ 所有种子数据初始化完成!")
    print("=" * 60)

if __name__ == '__main__':
    try:
        run_all_seeds()
    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()
        exit(1)
