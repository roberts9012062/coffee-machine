from app import create_app
from models.quick_link import QuickLink
from app import db

app = create_app()

with app.app_context():
    # 查找所有标题为"测试链接"的记录
    test_links = QuickLink.query.filter_by(title='测试链接').all()
    
    print(f'找到 {len(test_links)} 个测试链接')
    
    for link in test_links:
        print(f'删除: ID={link.id}, 标题={link.title}, URL={link.url}')
        db.session.delete(link)
    
    db.session.commit()
    print('清理完成！')
    
    # 显示剩余的链接
    remaining = QuickLink.query.all()
    print(f'\n剩余快速链接数量: {len(remaining)}')
    for link in remaining:
        print(f'  - {link.title} ({link.url})')

