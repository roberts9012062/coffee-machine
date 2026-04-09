from app import create_app
from models.quick_link import QuickLink

app = create_app()

with app.app_context():
    # 查询所有快速链接
    links = QuickLink.query.all()
    print(f'\n数据库中快速链接总数: {len(links)}')
    
    if len(links) == 0:
        print('❌ 数据库中没有快速链接数据！')
    else:
        print('\n快速链接列表:')
        for link in links:
            print(f'  ID: {link.id}')
            print(f'  标题: {link.title}')
            print(f'  URL: {link.url}')
            print(f'  图标: {link.icon}')
            print(f'  排序: {link.sort_order}')
            print(f'  激活: {link.is_active}')
            print(f'  需要认证: {link.requires_auth}')
            print(f'  点击数: {link.click_count}')
            print('-' * 50)
