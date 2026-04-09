"""
验证测试数据
检查所有数据是否正确生成并可以访问
"""
import requests
import json

BASE_URL = "http://127.0.0.1:5000"

print("\n" + "=" * 70)
print("测试数据验证报告")
print("=" * 70)

test_results = []

# 测试1: 获取产品列表
print("\n【测试1: 获取产品列表】")
print("-" * 70)
try:
    response = requests.get(f"{BASE_URL}/api/products")
    if response.status_code == 200:
        data = response.json()
        products = data.get('products', [])
        print(f"✅ 成功获取产品列表")
        print(f"   产品数量: {len(products)}")
        if products:
            first_product = products[0]
            print(f"   示例产品:")
            print(f"      - 名称: {first_product.get('name')}")
            print(f"      - 价格: ¥{first_product.get('price')}")
            print(f"      - 图片数量: {len(first_product.get('images', []))}")
            if first_product.get('images'):
                print(f"      - 第一张图片: {first_product.get('images')[0]}")
        test_results.append(("产品列表", True))
    else:
        print(f"❌ 获取失败: {response.status_code}")
        test_results.append(("产品列表", False))
except Exception as e:
    print(f"❌ 请求失败: {e}")
    test_results.append(("产品列表", False))

# 测试2: 获取分类列表
print("\n【测试2: 获取分类列表】")
print("-" * 70)
try:
    response = requests.get(f"{BASE_URL}/api/categories")
    if response.status_code == 200:
        data = response.json()
        categories = data if isinstance(data, list) else data.get('categories', [])
        print(f"✅ 成功获取分类列表")
        print(f"   分类数量: {len(categories)}")
        for cat in categories[:3]:
            print(f"      - {cat.get('name')}")
        test_results.append(("分类列表", True))
    else:
        print(f"❌ 获取失败")
        test_results.append(("分类列表", False))
except Exception as e:
    print(f"❌ 请求失败: {e}")
    test_results.append(("分类列表", False))

# 测试3: 获取广告
print("\n【测试3: 获取广告】")
print("-" * 70)
try:
    response = requests.get(f"{BASE_URL}/api/ads/public")
    if response.status_code == 200:
        data = response.json()
        ads = data.get('ads', [])
        print(f"✅ 成功获取广告")
        print(f"   广告数量: {len(ads)}")
        for ad in ads:
            print(f"      - {ad.get('title')}")
            print(f"        图片: {ad.get('image_url')}")
        test_results.append(("广告", True))
    else:
        print(f"❌ 获取失败")
        test_results.append(("广告", False))
except Exception as e:
    print(f"❌ 请求失败: {e}")
    test_results.append(("广告", False))

# 测试4: 获取推荐产品
print("\n【测试4: 获取推荐产品】")
print("-" * 70)
try:
    response = requests.get(f"{BASE_URL}/api/featured/public")
    if response.status_code == 200:
        data = response.json()
        featured = data.get('products', [])
        print(f"✅ 成功获取推荐产品")
        print(f"   推荐产品数量: {len(featured)}")
        for item in featured[:3]:
            prod = item.get('product', {})
            print(f"      - {prod.get('name')} (评分: {prod.get('rating')})")
        test_results.append(("推荐产品", True))
    else:
        print(f"❌ 获取失败")
        test_results.append(("推荐产品", False))
except Exception as e:
    print(f"❌ 请求失败: {e}")
    test_results.append(("推荐产品", False))

# 测试5: 获取版块内容
print("\n【测试5: 获取首页版块】")
print("-" * 70)
try:
    response = requests.get(f"{BASE_URL}/api/sections/hot_recommendation")
    if response.status_code == 200:
        data = response.json()
        section = data.get('section', {})
        items = section.get('items', [])
        print(f"✅ 成功获取版块")
        print(f"   版块标题: {section.get('title')}")
        print(f"   版块项目数: {len(items)}")
        test_results.append(("首页版块", True))
    else:
        print(f"❌ 获取失败: {response.status_code}")
        test_results.append(("首页版块", False))
except Exception as e:
    print(f"❌ 请求失败: {e}")
    test_results.append(("首页版块", False))

# 测试6: 获取产品详情(包括评论)
print("\n【测试6: 获取产品详情】")
print("-" * 70)
try:
    # 先获取产品列表
    response = requests.get(f"{BASE_URL}/api/products")
    if response.status_code == 200:
        products = response.json().get('products', [])
        if products:
            product_id = products[0]['id']
            
            # 获取产品详情
            detail_response = requests.get(f"{BASE_URL}/api/products/{product_id}")
            if detail_response.status_code == 200:
                product = detail_response.json()
                print(f"✅ 成功获取产品详情")
                print(f"   产品: {product.get('name')}")
                print(f"   品牌: {product.get('brand')}")
                print(f"   型号: {product.get('model')}")
                print(f"   特性数量: {len(product.get('features', []))}")
                print(f"   图片数量: {len(product.get('images', []))}")
                
                # 获取评论
                review_response = requests.get(f"{BASE_URL}/api/reviews?product_id={product_id}")
                if review_response.status_code == 200:
                    reviews = review_response.json().get('reviews', [])
                    print(f"   评论数量: {len(reviews)}")
                
                test_results.append(("产品详情", True))
            else:
                print(f"❌ 获取详情失败")
                test_results.append(("产品详情", False))
        else:
            print("⚠ 没有产品数据")
            test_results.append(("产品详情", False))
    else:
        print(f"❌ 获取产品列表失败")
        test_results.append(("产品详情", False))
except Exception as e:
    print(f"❌ 请求失败: {e}")
    test_results.append(("产品详情", False))

# 测试7: 登录并获取用户订单
print("\n【测试7: 用户订单】")
print("-" * 70)
try:
    # 登录
    login_response = requests.post(
        f"{BASE_URL}/api/users/login",
        json={"username": "user1", "password": "password123"}
    )
    
    if login_response.status_code == 200:
        token = login_response.json().get('access_token')
        
        # 获取订单
        orders_response = requests.get(
            f"{BASE_URL}/api/orders",
            headers={"Authorization": f"Bearer {token}"}
        )
        
        if orders_response.status_code == 200:
            orders = orders_response.json().get('orders', [])
            print(f"✅ 成功获取用户订单")
            print(f"   订单数量: {len(orders)}")
            if orders:
                print(f"   示例订单:")
                order = orders[0]
                print(f"      - 订单ID: {order.get('id')}")
                print(f"      - 总金额: ¥{order.get('total_amount')}")
                print(f"      - 状态: {order.get('status')}")
                print(f"      - 商品数: {len(order.get('items', []))}")
            test_results.append(("用户订单", True))
        else:
            print(f"❌ 获取订单失败")
            test_results.append(("用户订单", False))
    else:
        print(f"❌ 登录失败")
        test_results.append(("用户订单", False))
except Exception as e:
    print(f"❌ 请求失败: {e}")
    test_results.append(("用户订单", False))

# 汇总报告
print("\n" + "=" * 70)
print("验证结果汇总")
print("=" * 70)

passed = sum(1 for _, result in test_results if result)
total = len(test_results)

for test_name, result in test_results:
    status = "✅ 通过" if result else "❌ 失败"
    print(f"{status:10} | {test_name}")

print("\n" + "-" * 70)
print(f"总计: {passed}/{total} 通过 ({passed/total*100:.1f}%)")

if passed == total:
    print("\n🎉 所有测试数据验证通过!")
    print("\n占位图片示例:")
    print("  - 产品图片 (800x800): https://picsum.photos/800/800?random=1")
    print("  - 广告图片 (1200x400): https://picsum.photos/1200/400?random=101")
    print("\n✨ 测试数据已准备就绪,可以正常使用!")
else:
    print(f"\n⚠ 有 {total - passed} 个测试失败,请检查相关功能")

print("=" * 70 + "\n")
