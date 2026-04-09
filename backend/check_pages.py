"""
测试页面数据是否存在
"""
from models.page import Page
from app import create_app, db

app = create_app()

with app.app_context():
    pages = Page.query.all()
    print(f'\n数据库中共有 {len(pages)} 个页面:\n')
    
    if pages:
        for p in pages:
            status = "启用" if p.is_active else "禁用"
            print(f'  ✓ {p.title}')
            print(f'    - Slug: {p.slug}')
            print(f'    - URL: /pages/{p.slug}')
            print(f'    - 状态: {status}')
            print()
    else:
        print('  ✗ 数据库中没有页面数据\n')
        print('请先在“页面管理”中创建一些自定义页面。')
