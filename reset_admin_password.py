import psycopg2
import bcrypt

# 数据库连接参数
db_params = {
    'host': '192.168.6.58',
    'port': 5438,
    'database': 'kg-db',
    'user': 'bbsx123',
    'password': 'mateng321'
}

# 重置的密码
new_password = 'admin'

print("=== 重置管理员密码脚本 ===")
print(f"将要重置管理员密码为: {new_password}")

# 生成新的bcrypt哈希
hashed_password = bcrypt.hashpw(new_password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
print(f"生成的新密码哈希: {hashed_password}")

try:
    # 连接到数据库
    conn = psycopg2.connect(**db_params)
    conn.autocommit = True
    cursor = conn.cursor()
    
    # 更新admin用户的密码
    update_query = "UPDATE users SET password = %s WHERE username = %s"
    cursor.execute(update_query, (hashed_password, 'admin'))
    
    # 检查更新结果
    if cursor.rowcount > 0:
        print("✅ 管理员密码重置成功!")
        print("现在可以使用以下凭证登录:")
        print(f"用户名: admin")
        print(f"密码: {new_password}")
    else:
        print("⚠️  未找到admin用户，可能需要先运行数据库初始化脚本")
    
    # 关闭连接
    cursor.close()
    conn.close()
    
except Exception as e:
    print(f"❌ 密码重置失败: {e}")
    import traceback
    traceback.print_exc()

print("\n=== 脚本执行完成 ===")
