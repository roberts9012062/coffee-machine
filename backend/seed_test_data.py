"""
完整的测试数据生成脚本
使用占位图片服务生成所有必要的测试数据
"""
from app import create_app, db
from models.user import User
from models.product import Product
from models.category import Category
from models.order import Order, OrderItem
from models.review import Review, ReviewLike
from models.favorite import Favorite
from models.cart import Cart, CartItem
from models.ad import Ad
from models.featured_product import FeaturedProduct
from models.section import Section, SectionItem
from datetime import datetime, timedelta
import random

app = create_app()

# 占位图片配置
PLACEHOLDER_BASE = "https://picsum.photos"

def get_placeholder_image(width=390, height=350, index=None):
    """生成占位图片URL"""
    if index:
        return f"{PLACEHOLDER_BASE}/{width}/{height}?random={index}"
    return f"{PLACEHOLDER_BASE}/{width}/{height}?random={random.randint(1, 1000)}"

def clear_existing_test_data():
    """清除现有测试数据(保留管理员账号)"""
    print("\n清除现有测试数据...")
    with app.app_context():
        try:
            # 删除订单相关
            OrderItem.query.delete()
            Order.query.delete()
            
            # 删除评论相关
            ReviewLike.query.delete()
            Review.query.delete()
            
            # 删除收藏
            Favorite.query.delete()
            
            # 删除购物车
            CartItem.query.delete()
            Cart.query.delete()
            
            # 删除版块项
            SectionItem.query.delete()
            
            # 删除推荐产品
            FeaturedProduct.query.delete()
            
            # 删除广告
            Ad.query.delete()
            
            # 删除产品
            Product.query.delete()
            
            # 删除非管理员用户
            User.query.filter_by(is_admin=False).delete()
            
            db.session.commit()
            print("✓ 现有测试数据已清除")
        except Exception as e:
            db.session.rollback()
            print(f"✗ 清除数据失败: {e}")

def seed_users():
    """添加测试用户"""
    print("\n添加测试用户...")
    with app.app_context():
        users_data = [
            {
                'username': 'user1',
                'email': 'user1@example.com',
                'password': 'password123',
                'full_name': '张三',
                'phone': '13800138001',
                'address': '北京市朝阳区XX街道XX号'
            },
            {
                'username': 'user2',
                'email': 'user2@example.com',
                'password': 'password123',
                'full_name': '李四',
                'phone': '13800138002',
                'address': '上海市浦东新区XX路XX号'
            },
            {
                'username': 'user3',
                'email': 'user3@example.com',
                'password': 'password123',
                'full_name': '王五',
                'phone': '13800138003',
                'address': '广州市天河区XX大道XX号'
            },
            {
                'username': 'user4',
                'email': 'user4@example.com',
                'password': 'password123',
                'full_name': '赵六',
                'phone': '13800138004',
                'address': '深圳市南山区XX科技园XX栋'
            },
            {
                'username': 'user5',
                'email': 'user5@example.com',
                'password': 'password123',
                'full_name': '钱七',
                'phone': '13800138005',
                'address': '杭州市西湖区XX路XX号'
            }
        ]
        
        created_users = []
        for user_data in users_data:
            user = User(
                username=user_data['username'],
                email=user_data['email'],
                full_name=user_data['full_name'],
                phone=user_data['phone'],
                address=user_data['address']
            )
            user.set_password(user_data['password'])
            db.session.add(user)
            created_users.append(user)
        
        db.session.commit()
        print(f"✓ 已添加 {len(created_users)} 个测试用户")
        return created_users

def seed_products():
    """添加测试产品"""
    print("\n添加测试产品...")
    with app.app_context():
        # 获取分类
        categories = Category.query.all()
        if not categories:
            print("✗ 请先确保有分类数据")
            return []
        
        products_data = [
            # 全自动咖啡机
            {
                'name': 'Delonghi 德龙 ECAM23.460 全自动咖啡机',
                'description': '意式浓缩咖啡机，一键制作拿铁、卡布奇诺，13档研磨度调节，双锅炉系统，奶泡系统，可调节咖啡浓度和温度。',
                'price': 3999.00,
                'stock': 50,
                'category_id': categories[0].id if len(categories) > 0 else None,
                'brand': 'Delonghi',
                'model': 'ECAM23.460',
                'color': '黑色',
                'features': ['一键制作', '双锅炉', '13档研磨', '自动奶泡'],
                'images': [
                    get_placeholder_image(800, 800, 1),
                    get_placeholder_image(800, 800, 2),
                    get_placeholder_image(800, 800, 3)
                ],
                'rating': 4.8
            },
            {
                'name': 'Philips 飞利浦 EP2231 全自动咖啡机',
                'description': '荷兰进口，陶瓷研磨器，5档咖啡浓度调节，经典奶泡器，1.8L水箱，操作简便。',
                'price': 2999.00,
                'stock': 80,
                'category_id': categories[0].id if len(categories) > 0 else None,
                'brand': 'Philips',
                'model': 'EP2231',
                'color': '银色',
                'features': ['陶瓷研磨', '5档浓度', '1.8L水箱', '经典奶泡'],
                'images': [
                    get_placeholder_image(800, 800, 4),
                    get_placeholder_image(800, 800, 5)
                ],
                'rating': 4.6
            },
            {
                'name': 'Jura 优瑞 E8 全自动咖啡机',
                'description': '瑞士原装进口，智能预浸泡，脉冲萃取，精细奶泡系统，TFT彩色显示屏，一键清洁。',
                'price': 9999.00,
                'stock': 30,
                'category_id': categories[0].id if len(categories) > 0 else None,
                'brand': 'Jura',
                'model': 'E8',
                'color': '钢琴黑',
                'features': ['智能预浸泡', 'TFT显示屏', '一键清洁', '精细奶泡'],
                'images': [
                    get_placeholder_image(800, 800, 6),
                    get_placeholder_image(800, 800, 7),
                    get_placeholder_image(800, 800, 8),
                    get_placeholder_image(800, 800, 9)
                ],
                'rating': 4.9
            },
            # 半自动咖啡机
            {
                'name': 'Breville 铂富 BES870XL 半自动咖啡机',
                'description': '专业意式咖啡机，PID温控，15bar压力，精准研磨，蒸汽奶泡棒，适合咖啡爱好者。',
                'price': 4599.00,
                'stock': 40,
                'category_id': categories[1].id if len(categories) > 1 else None,
                'brand': 'Breville',
                'model': 'BES870XL',
                'color': '不锈钢',
                'features': ['PID温控', '15bar压力', '精准研磨', '专业蒸汽棒'],
                'images': [
                    get_placeholder_image(800, 800, 10),
                    get_placeholder_image(800, 800, 11)
                ],
                'rating': 4.7
            },
            {
                'name': 'Gaggia 佳吉亚 Classic Pro 半自动咖啡机',
                'description': '意大利经典款，商用级58mm冲煮头，三通电磁阀，专业蒸汽系统，不锈钢机身。',
                'price': 3299.00,
                'stock': 60,
                'category_id': categories[1].id if len(categories) > 1 else None,
                'brand': 'Gaggia',
                'model': 'Classic Pro',
                'color': '不锈钢',
                'features': ['58mm冲煮头', '三通电磁阀', '专业蒸汽', '不锈钢机身'],
                'images': [
                    get_placeholder_image(800, 800, 12),
                    get_placeholder_image(800, 800, 13)
                ],
                'rating': 4.5
            },
            # 胶囊咖啡机
            {
                'name': 'Nespresso 奈斯派索 Essenza Mini 胶囊咖啡机',
                'description': '超紧凑设计，19bar高压萃取，30秒快速预热，双杯量选择，适合小空间使用。',
                'price': 899.00,
                'stock': 120,
                'category_id': categories[2].id if len(categories) > 2 else None,
                'brand': 'Nespresso',
                'model': 'Essenza Mini',
                'color': '红色',
                'features': ['紧凑设计', '19bar压力', '快速预热', '双杯量'],
                'images': [
                    get_placeholder_image(800, 800, 14),
                    get_placeholder_image(800, 800, 15)
                ],
                'rating': 4.4
            },
            {
                'name': 'Dolce Gusto 多趣酷思 Genio S Plus 胶囊咖啡机',
                'description': '智能胶囊识别，冷热双饮，15bar高压，触控操作，多种饮品选择。',
                'price': 799.00,
                'stock': 100,
                'category_id': categories[2].id if len(categories) > 2 else None,
                'brand': 'Dolce Gusto',
                'model': 'Genio S Plus',
                'color': '白色',
                'features': ['智能识别', '冷热双饮', '触控操作', '多种饮品'],
                'images': [
                    get_placeholder_image(800, 800, 16),
                    get_placeholder_image(800, 800, 17)
                ],
                'rating': 4.3
            },
            # 手冲咖啡器具
            {
                'name': 'Hario V60 手冲咖啡套装',
                'description': '经典V60滤杯，陶瓷材质，螺旋肋骨设计，配手冲壶和滤纸，适合精品咖啡爱好者。',
                'price': 299.00,
                'stock': 200,
                'category_id': categories[3].id if len(categories) > 3 else None,
                'brand': 'Hario',
                'model': 'V60',
                'color': '白色',
                'features': ['陶瓷滤杯', '螺旋肋骨', '手冲壶', '精品咖啡'],
                'images': [
                    get_placeholder_image(800, 800, 18),
                    get_placeholder_image(800, 800, 19)
                ],
                'rating': 4.6
            },
            {
                'name': 'Kalita Wave 185 手冲咖啡滤杯',
                'description': '日本原装，平底波浪滤杯，三孔萃取，不锈钢材质，萃取均匀稳定。',
                'price': 189.00,
                'stock': 150,
                'category_id': categories[3].id if len(categories) > 3 else None,
                'brand': 'Kalita',
                'model': 'Wave 185',
                'color': '不锈钢',
                'features': ['平底设计', '波浪滤杯', '三孔萃取', '不锈钢'],
                'images': [
                    get_placeholder_image(800, 800, 20)
                ],
                'rating': 4.5
            },
            # 咖啡豆研磨机
            {
                'name': 'Baratza Encore 电动咖啡研磨机',
                'description': '40档研磨度调节，锥刀研磨，低速运转减少热量，适合各种冲煮方式。',
                'price': 1299.00,
                'stock': 70,
                'category_id': categories[4].id if len(categories) > 4 else None,
                'brand': 'Baratza',
                'model': 'Encore',
                'color': '黑色',
                'features': ['40档研磨', '锥刀设计', '低速运转', '多用途'],
                'images': [
                    get_placeholder_image(800, 800, 21),
                    get_placeholder_image(800, 800, 22)
                ],
                'rating': 4.7
            },
            {
                'name': 'Timemore 泰摩 C2 手摇咖啡磨豆机',
                'description': '便携手摇，S2C660不锈钢刀盘，36档刻度调节，铝合金机身，适合户外使用。',
                'price': 299.00,
                'stock': 180,
                'category_id': categories[4].id if len(categories) > 4 else None,
                'brand': 'Timemore',
                'model': 'C2',
                'color': '黑色',
                'features': ['手摇便携', 'S2C660刀盘', '36档刻度', '铝合金'],
                'images': [
                    get_placeholder_image(800, 800, 23)
                ],
                'rating': 4.6
            },
            {
                'name': 'Fellow Ode 电动咖啡研磨机',
                'description': '专为手冲设计，64mm平刀，11档研磨度，低噪音，防静电设计。',
                'price': 2599.00,
                'stock': 50,
                'category_id': categories[4].id if len(categories) > 4 else None,
                'brand': 'Fellow',
                'model': 'Ode',
                'color': '白色',
                'features': ['64mm平刀', '11档研磨', '低噪音', '防静电'],
                'images': [
                    get_placeholder_image(800, 800, 24),
                    get_placeholder_image(800, 800, 25)
                ],
                'rating': 4.8
            }
        ]
        
        created_products = []
        for product_data in products_data:
            product = Product(**product_data)
            db.session.add(product)
            created_products.append(product)
        
        db.session.commit()
        print(f"✓ 已添加 {len(created_products)} 个测试产品")
        return created_products

def seed_orders(users, products):
    """添加测试订单"""
    print("\n添加测试订单...")
    with app.app_context():
        if not users or not products:
            print("✗ 需要先有用户和产品数据")
            return []
        
        created_orders = []
        statuses = ['pending', 'paid', 'shipped', 'delivered']
        payment_methods = ['支付宝', '微信支付', '信用卡']
        
        # 为每个用户创建1-3个订单
        for user in users[:3]:  # 只为前3个用户创建订单
            num_orders = random.randint(1, 3)
            for i in range(num_orders):
                # 随机选择1-3个产品
                order_products = random.sample(products, random.randint(1, 3))
                
                order = Order(
                    user_id=user.id,
                    total_amount=0,  # 稍后计算
                    status=random.choice(statuses),
                    shipping_address=user.address,
                    contact_phone=user.phone,
                    payment_method=random.choice(payment_methods),
                    created_at=datetime.utcnow() - timedelta(days=random.randint(1, 30))
                )
                
                total = 0
                for product in order_products:
                    quantity = random.randint(1, 3)
                    unit_price = product.price
                    
                    order_item = OrderItem(
                        order=order,
                        product_id=product.id,
                        quantity=quantity,
                        unit_price=unit_price
                    )
                    total += float(unit_price) * quantity
                    db.session.add(order_item)
                
                order.total_amount = total
                db.session.add(order)
                created_orders.append(order)
        
        db.session.commit()
        print(f"✓ 已添加 {len(created_orders)} 个测试订单")
        return created_orders

def seed_reviews(users, products):
    """添加测试评论"""
    print("\n添加测试评论...")
    with app.app_context():
        if not users or not products:
            print("✗ 需要先有用户和产品数据")
            return []
        
        comments = [
            "非常好用，咖啡味道很棒！",
            "质量不错，值得购买。",
            "操作简单，适合新手。",
            "外观漂亮，功能齐全。",
            "性价比很高，推荐！",
            "萃取效果很好，奶泡细腻。",
            "声音有点大，但可以接受。",
            "物流很快，包装完好。",
            "用了一段时间，很满意。",
            "符合预期，会推荐给朋友。"
        ]
        
        created_reviews = []
        # 为每个产品添加2-5个评论
        for product in products:
            num_reviews = random.randint(2, 5)
            review_users = random.sample(users, min(num_reviews, len(users)))
            
            for user in review_users:
                review = Review(
                    user_id=user.id,
                    product_id=product.id,
                    rating=random.randint(3, 5),
                    comment=random.choice(comments),
                    created_at=datetime.utcnow() - timedelta(days=random.randint(1, 60))
                )
                db.session.add(review)
                created_reviews.append(review)
        
        db.session.commit()
        
        # 更新产品评分
        for product in products:
            reviews = Review.query.filter_by(product_id=product.id).all()
            if reviews:
                avg_rating = sum(r.rating for r in reviews) / len(reviews)
                product.rating = round(avg_rating, 1)
                product.review_count = len(reviews)
        
        db.session.commit()
        print(f"✓ 已添加 {len(created_reviews)} 条测试评论")
        return created_reviews

def seed_favorites(users, products):
    """添加测试收藏"""
    print("\n添加测试收藏...")
    with app.app_context():
        if not users or not products:
            print("✗ 需要先有用户和产品数据")
            return []
        
        created_favorites = []
        # 每个用户收藏2-5个产品
        for user in users:
            num_favorites = random.randint(2, 5)
            favorite_products = random.sample(products, min(num_favorites, len(products)))
            
            for product in favorite_products:
                favorite = Favorite(
                    user_id=user.id,
                    product_id=product.id
                )
                db.session.add(favorite)
                created_favorites.append(favorite)
        
        db.session.commit()
        print(f"✓ 已添加 {len(created_favorites)} 个测试收藏")
        return created_favorites

def seed_ads(products):
    """添加测试广告"""
    print("\n添加测试广告...")
    with app.app_context():
        ads_data = [
            {
                'title': '新品上市 - 德龙全自动咖啡机',
                'image_url': get_placeholder_image(1200, 400, 101),
                'link_url': '/products',
                'sort_order': 1,
                'is_active': True
            },
            {
                'title': '限时优惠 - 飞利浦咖啡机8折',
                'image_url': get_placeholder_image(1200, 400, 102),
                'link_url': '/products',
                'sort_order': 2,
                'is_active': True
            },
            {
                'title': '精品手冲器具专场',
                'image_url': get_placeholder_image(1200, 400, 103),
                'link_url': '/products',
                'sort_order': 3,
                'is_active': True
            }
        ]
        
        created_ads = []
        for ad_data in ads_data:
            ad = Ad(**ad_data)
            db.session.add(ad)
            created_ads.append(ad)
        
        db.session.commit()
        print(f"✓ 已添加 {len(created_ads)} 个测试广告")
        return created_ads

def seed_featured_products(products):
    """添加推荐产品"""
    print("\n添加推荐产品...")
    with app.app_context():
        if not products:
            print("✗ 需要先有产品数据")
            return []
        
        # 选择评分最高的6个产品作为推荐
        featured_products_list = sorted(products, key=lambda p: p.rating, reverse=True)[:6]
        
        created_featured = []
        for i, product in enumerate(featured_products_list):
            featured = FeaturedProduct(
                product_id=product.id,
                sort_order=i + 1
            )
            db.session.add(featured)
            created_featured.append(featured)
        
        db.session.commit()
        print(f"✓ 已添加 {len(created_featured)} 个推荐产品")
        return created_featured

def seed_section_items(products):
    """添加版块项目"""
    print("\n添加版块项目...")
    with app.app_context():
        if not products:
            print("✗ 需要先有产品数据")
            return []
        
        sections = Section.query.all()
        if not sections:
            print("✗ 需要先有版块数据")
            return []
        
        created_items = []
        for section in sections:
            # 为每个版块添加4-6个产品
            num_items = random.randint(4, min(6, len(products)))
            section_products = random.sample(products, num_items)
            
            for i, product in enumerate(section_products):
                item = SectionItem(
                    section_id=section.id,
                    product_id=product.id,
                    sort_order=i + 1,
                    is_active=True
                )
                db.session.add(item)
                created_items.append(item)
        
        db.session.commit()
        print(f"✓ 已添加 {len(created_items)} 个版块项目")
        return created_items

def run_all_seeds():
    """执行所有测试数据生成"""
    print("\n" + "=" * 70)
    print("开始生成测试数据")
    print("=" * 70)
    
    with app.app_context():
        # 清除现有测试数据
        clear_existing_test_data()
        
        # 生成测试数据
        users = seed_users()
        products = seed_products()
        
        # 刷新session确保对象绑定
        db.session.flush()
        
        # 重新查询以确保对象在session中
        users = User.query.filter_by(is_admin=False).all()
        products = Product.query.all()
        
        orders = seed_orders(users, products)
        reviews = seed_reviews(users, products)
        favorites = seed_favorites(users, products)
        ads = seed_ads(products)
        featured = seed_featured_products(products)
        section_items = seed_section_items(products)
        
        print("\n" + "=" * 70)
        print("测试数据生成完成!")
        print("=" * 70)
        print(f"\n数据统计:")
        print(f"  用户: {len(users)}")
        print(f"  产品: {len(products)}")
        print(f"  订单: {len(orders)}")
        print(f"  评论: {len(reviews)}")
        print(f"  收藏: {len(favorites)}")
        print(f"  广告: {len(ads)}")
        print(f"  推荐产品: {len(featured)}")
        print(f"  版块项目: {len(section_items)}")
        print("\n✨ 所有测试数据已就绪!")
        print("=" * 70 + "\n")

if __name__ == '__main__':
    try:
        run_all_seeds()
    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()
        exit(1)
