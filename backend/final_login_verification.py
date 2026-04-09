"""
最终登录验证脚本
全面验证登录功能的各个方面
"""
import requests
import json
from datetime import datetime

BASE_URL = "http://127.0.0.1:5000"

print("\n" + "=" * 70)
print("最终登录验证报告")
print(f"测试时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("=" * 70)

test_results = []

# 测试1: 健康检查
print("\n【测试1: 服务器健康检查】")
print("-" * 70)
try:
    response = requests.get(f"{BASE_URL}/api/health", timeout=5)
    if response.status_code == 200:
        print("✅ 服务器运行正常")
        test_results.append(("服务器健康检查", True))
    else:
        print("❌ 服务器响应异常")
        test_results.append(("服务器健康检查", False))
except Exception as e:
    print(f"❌ 无法连接服务器: {e}")
    test_results.append(("服务器健康检查", False))

# 测试2: 管理员登录 (用户名)
print("\n【测试2: 管理员登录 - 使用用户名】")
print("-" * 70)
admin_token = None
try:
    response = requests.post(
        f"{BASE_URL}/api/users/login",
        json={"username": "admin", "password": "admin"},
        headers={"Content-Type": "application/json"},
        timeout=5
    )
    
    if response.status_code == 200:
        data = response.json()
        admin_token = data.get('access_token')
        user = data.get('user', {})
        
        print("✅ 登录成功")
        print(f"   用户ID: {user.get('id')}")
        print(f"   用户名: {user.get('username')}")
        print(f"   是否管理员: {user.get('is_admin')}")
        print(f"   Token长度: {len(admin_token) if admin_token else 0}")
        test_results.append(("管理员登录(用户名)", True))
    else:
        print(f"❌ 登录失败: {response.text}")
        test_results.append(("管理员登录(用户名)", False))
except Exception as e:
    print(f"❌ 请求失败: {e}")
    test_results.append(("管理员登录(用户名)", False))

# 测试3: 管理员登录 (邮箱)
print("\n【测试3: 管理员登录 - 使用邮箱】")
print("-" * 70)
try:
    response = requests.post(
        f"{BASE_URL}/api/users/login",
        json={"email": "admin@example.com", "password": "admin"},
        headers={"Content-Type": "application/json"},
        timeout=5
    )
    
    if response.status_code == 200:
        print("✅ 邮箱登录成功")
        test_results.append(("管理员登录(邮箱)", True))
    else:
        print(f"❌ 邮箱登录失败: {response.text}")
        test_results.append(("管理员登录(邮箱)", False))
except Exception as e:
    print(f"❌ 请求失败: {e}")
    test_results.append(("管理员登录(邮箱)", False))

# 测试4: 管理员专用登录端点
print("\n【测试4: 管理员专用登录端点】")
print("-" * 70)
try:
    response = requests.post(
        f"{BASE_URL}/api/users/admin/login",
        json={"username": "admin", "password": "admin"},
        headers={"Content-Type": "application/json"},
        timeout=5
    )
    
    if response.status_code == 200:
        print("✅ 管理员专用端点登录成功")
        test_results.append(("管理员专用登录", True))
    else:
        print(f"❌ 管理员登录失败: {response.text}")
        test_results.append(("管理员专用登录", False))
except Exception as e:
    print(f"❌ 请求失败: {e}")
    test_results.append(("管理员专用登录", False))

# 测试5: Token验证 - 获取用户信息
if admin_token:
    print("\n【测试5: JWT Token验证】")
    print("-" * 70)
    try:
        response = requests.get(
            f"{BASE_URL}/api/users/profile",
            headers={"Authorization": f"Bearer {admin_token}"},
            timeout=5
        )
        
        if response.status_code == 200:
            user = response.json().get('user', {})
            print("✅ Token验证成功")
            print(f"   获取到用户: {user.get('username')}")
            test_results.append(("JWT Token验证", True))
        else:
            print(f"❌ Token验证失败: {response.text}")
            test_results.append(("JWT Token验证", False))
    except Exception as e:
        print(f"❌ 请求失败: {e}")
        test_results.append(("JWT Token验证", False))

# 测试6: 错误密码处理
print("\n【测试6: 错误密码拒绝】")
print("-" * 70)
try:
    response = requests.post(
        f"{BASE_URL}/api/users/login",
        json={"username": "admin", "password": "wrongpassword"},
        headers={"Content-Type": "application/json"},
        timeout=5
    )
    
    if response.status_code == 401:
        print("✅ 正确拒绝错误密码")
        test_results.append(("错误密码拒绝", True))
    else:
        print(f"⚠ 未正确处理错误密码")
        test_results.append(("错误密码拒绝", False))
except Exception as e:
    print(f"❌ 请求失败: {e}")
    test_results.append(("错误密码拒绝", False))

# 测试7: 不存在用户处理
print("\n【测试7: 不存在用户拒绝】")
print("-" * 70)
try:
    response = requests.post(
        f"{BASE_URL}/api/users/login",
        json={"username": "nonexistent", "password": "anypassword"},
        headers={"Content-Type": "application/json"},
        timeout=5
    )
    
    if response.status_code == 401:
        print("✅ 正确拒绝不存在的用户")
        test_results.append(("不存在用户拒绝", True))
    else:
        print(f"⚠ 未正确处理不存在的用户")
        test_results.append(("不存在用户拒绝", False))
except Exception as e:
    print(f"❌ 请求失败: {e}")
    test_results.append(("不存在用户拒绝", False))

# 测试8: 访问需要管理员权限的端点
if admin_token:
    print("\n【测试8: 管理员权限验证】")
    print("-" * 70)
    try:
        response = requests.get(
            f"{BASE_URL}/api/users/users",
            headers={"Authorization": f"Bearer {admin_token}"},
            timeout=5
        )
        
        if response.status_code == 200:
            users = response.json().get('users', [])
            print(f"✅ 管理员权限验证成功")
            print(f"   获取到 {len(users)} 个用户")
            test_results.append(("管理员权限验证", True))
        else:
            print(f"❌ 权限验证失败: {response.text}")
            test_results.append(("管理员权限验证", False))
    except Exception as e:
        print(f"❌ 请求失败: {e}")
        test_results.append(("管理员权限验证", False))

# 汇总报告
print("\n" + "=" * 70)
print("测试结果汇总")
print("=" * 70)

passed = sum(1 for _, result in test_results if result)
total = len(test_results)

for test_name, result in test_results:
    status = "✅ 通过" if result else "❌ 失败"
    print(f"{status:10} | {test_name}")

print("\n" + "-" * 70)
print(f"总计: {passed}/{total} 通过 ({passed/total*100:.1f}%)")

if passed == total:
    print("\n🎉 所有测试通过! 登录功能完全正常!")
    print("\n管理员登录凭据:")
    print("   用户名: admin")
    print("   密码: admin")
    print("   邮箱: admin@example.com")
else:
    print(f"\n⚠ 有 {total - passed} 个测试失败,请检查相关功能")

print("=" * 70 + "\n")
