from app import create_app, db
from models.system_config import SystemConfig

app = create_app()

with app.app_context():
    # 联系我们配置项
    contact_configs = [
        {
            'key': 'contact_phone',
            'value': '400-123-4567',
            'description': '联系电话'
        },
        {
            'key': 'contact_email',
            'value': 'info@coffeemachine.com',
            'description': '联系邮箱'
        },
        {
            'key': 'contact_address',
            'value': '北京市朝阳区咖啡大厦100号',
            'description': '公司地址'
        },
        {
            'key': 'contact_hours',
            'value': '周一至周五 9:00-18:00',
            'description': '营业时间'
        },
        {
            'key': 'contact_other',
            'value': '',
            'description': '其他联系信息'
        }
    ]
    
    for config_data in contact_configs:
        existing = SystemConfig.query.filter_by(key=config_data['key']).first()
        if not existing:
            config = SystemConfig(
                key=config_data['key'],
                value=config_data['value'],
                description=config_data['description']
            )
            db.session.add(config)
            print(f"✓ 添加配置: {config_data['key']} = {config_data['value']}")
        else:
            print(f"- 配置已存在: {config_data['key']}")
    
    db.session.commit()
    print("\n✅ 联系信息配置初始化完成！")
