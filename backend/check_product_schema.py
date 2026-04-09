from app import create_app, db
from sqlalchemy import inspect, text

app = create_app()

with app.app_context():
    # 检查products表的结构
    inspector = inspect(db.engine)
    
    print("Products表的列信息:")
    print("=" * 70)
    
    columns = inspector.get_columns('products')
    for col in columns:
        print(f"{col['name']:20} | {str(col['type']):30} | nullable: {col['nullable']}")
    
    # 直接查询数据库获取详细信息
    print("\n详细的字段类型信息:")
    print("=" * 70)
    
    result = db.session.execute(text("""
        SELECT column_name, data_type, udt_name
        FROM information_schema.columns
        WHERE table_name = 'products'
        ORDER BY ordinal_position
    """))
    
    for row in result:
        print(f"{row[0]:20} | {row[1]:20} | {row[2]}")
