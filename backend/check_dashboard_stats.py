#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
检查仪表盘统计数据
"""
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from models.user import User
from models.product import Product
from models.order import Order
from models.review import Review

def check_stats():
    """检查统计数据"""
    app = create_app()
    
    with app.app_context():
        print("=" * 60)
        print("📊 仪表盘统计数据检查")
        print("=" * 60)
        
        # 用户统计
        total_users = User.query.count()
        admin_users = User.query.filter_by(is_admin=True).count()
        normal_users = User.query.filter_by(is_admin=False).count()
        
        print(f"\n👥 用户统计:")
        print(f"   总用户数: {total_users}")
        print(f"   管理员: {admin_users}")
        print(f"   普通用户: {normal_users}")
        
        # 商品统计
        total_products = Product.query.count()
        active_products = Product.query.filter_by(is_active=True).count()
        inactive_products = Product.query.filter_by(is_active=False).count()
        
        print(f"\n📦 商品统计:")
        print(f"   总商品数: {total_products}")
        print(f"   已上架: {active_products}")
        print(f"   已下架: {inactive_products}")
        
        # 订单统计
        total_orders = Order.query.count()
        pending_orders = Order.query.filter_by(status='pending').count()
        paid_orders = Order.query.filter_by(status='paid').count()
        shipped_orders = Order.query.filter_by(status='shipped').count()
        delivered_orders = Order.query.filter_by(status='delivered').count()
        cancelled_orders = Order.query.filter_by(status='cancelled').count()
        
        print(f"\n📋 订单统计:")
        print(f"   总订单数: {total_orders}")
        print(f"   待付款: {pending_orders}")
        print(f"   已付款: {paid_orders}")
        print(f"   已发货: {shipped_orders}")
        print(f"   已送达: {delivered_orders}")
        print(f"   已取消: {cancelled_orders}")
        
        # 评价统计
        total_reviews = Review.query.count()
        avg_rating = db.session.query(db.func.avg(Review.rating)).scalar()
        
        print(f"\n⭐ 评价统计:")
        print(f"   总评价数: {total_reviews}")
        if avg_rating:
            print(f"   平均评分: {avg_rating:.2f}")
        else:
            print(f"   平均评分: 0.00")
        
        # 评分分布
        print(f"\n   评分分布:")
        for rating in range(1, 6):
            count = Review.query.filter_by(rating=rating).count()
            percentage = (count / total_reviews * 100) if total_reviews > 0 else 0
            stars = "⭐" * rating
            print(f"   {stars} ({rating}星): {count} ({percentage:.1f}%)")
        
        print("\n" + "=" * 60)
        print("✅ 统计检查完成!")
        print("=" * 60)
        
        # 返回统计数据
        return {
            'users': total_users,
            'products': total_products,
            'orders': total_orders,
            'reviews': total_reviews
        }

if __name__ == '__main__':
    stats = check_stats()
    print(f"\n💡 API应该返回的统计数据:")
    print(f"   totalUsers: {stats['users']}")
    print(f"   totalProducts: {stats['products']}")
    print(f"   totalOrders: {stats['orders']}")
    print(f"   totalReviews: {stats['reviews']}")
