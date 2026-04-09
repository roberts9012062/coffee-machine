import psycopg2
import os

# 数据库连接参数
db_params = {
    'host': '192.168.6.58',
    'port': 5438,
    'database': 'kg-db',
    'user': 'bbsx123',
    'password': 'mateng321'
}

try:
    # 连接到PostgreSQL数据库
    conn = psycopg2.connect(**db_params)
    conn.autocommit = True
    
    # 创建游标对象
    cursor = conn.cursor()
    
    print("成功连接到kg-db数据库")
    
    # 读取SQL文件内容
    schema_file_path = os.path.join(os.path.dirname(__file__), 'schema.sql')
    with open(schema_file_path, 'r', encoding='utf-8') as f:
        sql_commands = f.read()
    
    # 执行SQL命令
    print("正在执行SQL脚本，创建数据库表结构...")
    cursor.execute(sql_commands)
    
    print("数据库表结构创建成功!")
    print("\n已创建的表:")
    print("  [用户相关]")
    print("    - users (用户表)")
    print("  [商品相关]")
    print("    - categories (分类表)")
    print("    - products (商品表)")
    print("  [订单相关]")
    print("    - orders (订单表)")
    print("    - order_items (订单项表)")
    print("  [评价和收藏]")
    print("    - reviews (评价表)")
    print("    - review_likes (评价点赞表)")
    print("    - favorites (收藏表)")
    print("  [购物车]")
    print("    - carts (购物车表)")
    print("    - cart_items (购物车项表)")
    print("  [前台展示]")
    print("    - ads (广告表)")
    print("    - featured_products (推荐商品表)")
    print("    - menus (菜单表)")
    print("    - quick_links (快捷链接表)")
    print("    - pages (自定义页面表)")
    print("    - sections (版块表)")
    print("    - section_items (版块项表)")
    print("  [系统配置]")
    print("    - system_configs (系统配置表)")
    print("    - email_templates (邮件模板表)")
    print("    - email_verifications (邮件验证表)")
    print("    - themes (主题风格表)")
    print("    - theme_versions (主题版本表)")
    print("    - operation_logs (操作日志表)")
    print("\n已插入基础数据:")
    print("  - 默认管理员账号: admin / admin123")
    print("  - 5个咖啡机分类")
    print("  - 4个系统配置项")
    print("\n已创建索引优化:")
    print("  - 商品、订单、评价、收藏等表的外键索引")
    print("  - 菜单、版块等表的查询优化索引")
    
    # 关闭游标和连接
    cursor.close()
    conn.close()
    
    print("数据库初始化完成!")
    
except Exception as e:
    print(f"错误: {e}")
    import traceback
    traceback.print_exc()
finally:
    # 确保连接关闭
    if 'cursor' in locals() and cursor:
        cursor.close()
    if 'conn' in locals() and conn:
        conn.close()