"""
登录问题诊断脚本
系统性排查管理员登录失败的原因
"""
from app import create_app, db
from models.user import User
import bcrypt

app = create_app()

print("\n" + "=" * 70)
print("登录问题诊断报告")
print("=" * 70)

with app.app_context():
    # 1. 检查管理员账号
    print("\n【步骤1: 验证管理员账号】")
    print("-" * 70)
    
    admin = User.query.filter_by(username='admin').first()
    if admin:
        print("✅ 管理员账号存在")
        print(f"   ID: {admin.id}")
        print(f"   用户名: {admin.username}")
        print(f"   邮箱: {admin.email}")
        print(f"   全名: {admin.full_name}")
        print(f"   是否管理员: {admin.is_admin}")
        print(f"   密码哈希: {admin.password[:20]}..." if admin.password else "   密码哈希: None")
        print(f"   创建时间: {admin.created_at}")
    else:
        print("❌ 管理员账号不存在!")
        print("   需要创建管理员账号")
    
    # 2. 检查密码验证逻辑
    print("\n【步骤2: 测试密码验证逻辑】")
    print("-" * 70)
    
    if admin:
        # 测试正确密码
        test_password = 'admin'
        try:
            is_valid = admin.check_password(test_password)
            if is_valid:
                print(f"✅ 密码验证成功 (测试密码: '{test_password}')")
            else:
                print(f"❌ 密码验证失败 (测试密码: '{test_password}')")
                print("   问题: 密码哈希可能不匹配")
        except Exception as e:
            print(f"❌ 密码验证出错: {e}")
        
        # 手动验证bcrypt
        print("\n   手动验证bcrypt:")
        try:
            manual_check = bcrypt.checkpw(
                test_password.encode('utf-8'), 
                admin.password.encode('utf-8')
            )
            print(f"   bcrypt.checkpw 结果: {manual_check}")
        except Exception as e:
            print(f"   bcrypt验证错误: {e}")
    
    # 3. 检查数据库查询
    print("\n【步骤3: 验证数据库查询】")
    print("-" * 70)
    
    try:
        # 按用户名查询
        user_by_name = User.query.filter_by(username='admin').first()
        print(f"✅ 按用户名查询: {'成功' if user_by_name else '失败'}")
        
        # 按邮箱查询
        user_by_email = User.query.filter_by(email='admin@example.com').first()
        print(f"✅ 按邮箱查询: {'成功' if user_by_email else '失败'}")
        
        # 统计用户数
        total_users = User.query.count()
        print(f"✅ 用户总数: {total_users}")
        
        # 统计管理员数
        admin_count = User.query.filter_by(is_admin=True).count()
        print(f"✅ 管理员数量: {admin_count}")
        
    except Exception as e:
        print(f"❌ 数据库查询错误: {e}")
    
    # 4. 检查用户模型方法
    print("\n【步骤4: 检查User模型方法】")
    print("-" * 70)
    
    if admin:
        try:
            # 检查to_dict方法
            user_dict = admin.to_dict()
            print(f"✅ to_dict() 方法正常")
            print(f"   返回字段: {list(user_dict.keys())}")
            
            # 检查set_password方法
            test_user = User(username='test', email='test@test.com')
            test_user.set_password('test123')
            print(f"✅ set_password() 方法正常")
            print(f"   生成的哈希长度: {len(test_user.password)}")
            
            # 验证新密码
            is_valid = test_user.check_password('test123')
            print(f"✅ check_password() 方法正常: {is_valid}")
            
        except Exception as e:
            print(f"❌ 模型方法错误: {e}")
    
    # 5. 生成测试凭据
    print("\n【步骤5: 生成测试凭据】")
    print("-" * 70)
    
    if admin:
        print("可用于测试的登录凭据:")
        print(f"   用户名: admin")
        print(f"   邮箱: {admin.email}")
        print(f"   密码: admin")
        print(f"   管理员权限: {admin.is_admin}")

print("\n" + "=" * 70)
print("诊断完成")
print("=" * 70 + "\n")
