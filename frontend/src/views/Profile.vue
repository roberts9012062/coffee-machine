<template>
  <div>
    <h1 class="text-2xl font-bold mb-6">个人中心</h1>
    
    <!-- 导航标签 -->
    <div class="border-b mb-6">
      <ul class="flex space-x-8">
        <li>
          <button 
            :class="{ 'text-primary border-b-2 border-primary': activeTab === 'profile', 'text-gray-500 hover:text-gray-700': activeTab !== 'profile' }" 
            class="py-3 px-1 font-medium text-sm" 
            @click="activeTab = 'profile'"
          >
            个人信息
          </button>
        </li>
        <li>
          <button 
            :class="{ 'text-primary border-b-2 border-primary': activeTab === 'orders', 'text-gray-500 hover:text-gray-700': activeTab !== 'orders' }" 
            class="py-3 px-1 font-medium text-sm" 
            @click="activeTab = 'orders'"
          >
            订单历史
          </button>
        </li>
        <li>
          <button 
            :class="{ 'text-primary border-b-2 border-primary': activeTab === 'favorites', 'text-gray-500 hover:text-gray-700': activeTab !== 'favorites' }" 
            class="py-3 px-1 font-medium text-sm" 
            @click="activeTab = 'favorites'"
          >
            收藏列表
          </button>
        </li>
      </ul>
    </div>
    
    <!-- 个人信息 -->
    <div v-if="activeTab === 'profile'" class="bg-white rounded-lg shadow-md p-6">
      <h2 class="text-xl font-medium mb-4">个人信息</h2>
      <form @submit.prevent="updateProfile">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">用户名</label>
            <input 
              type="text" 
              v-model="userInfo.username" 
              class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
              readonly
            >
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">邮箱</label>
            <input 
              type="email" 
              v-model="userInfo.email" 
              class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
              readonly
            >
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">姓名</label>
            <input 
              type="text" 
              v-model="userInfo.full_name" 
              class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
            >
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">电话</label>
            <input 
              type="tel" 
              v-model="userInfo.phone" 
              class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
            >
          </div>
          <div class="md:col-span-2">
            <label class="block text-sm font-medium text-gray-700 mb-1">地址</label>
            <textarea 
              v-model="userInfo.address" 
              rows="3" 
              class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
            ></textarea>
          </div>
        </div>
        <div class="mt-6 flex justify-end">
          <button type="submit" class="btn btn-primary">
            更新信息
          </button>
        </div>
      </form>
    </div>
    
    <!-- 订单历史 -->
    <div v-if="activeTab === 'orders'" class="bg-white rounded-lg shadow-md p-6">
      <h2 class="text-xl font-medium mb-4">订单历史</h2>
      
      <div v-if="orders.length === 0" class="text-center py-10 text-gray-500">
        <p>您还没有订单记录</p>
        <router-link to="/products" class="text-primary hover:underline mt-2 inline-block">去购物</router-link>
      </div>
      
      <div v-else class="space-y-4">
        <div v-for="order in orders" :key="order.id" class="border rounded-lg p-4">
          <div class="flex flex-col sm:flex-row justify-between items-start sm:items-center mb-3">
            <div>
              <h3 class="font-medium">订单号: {{ order.id }}</h3>
              <p class="text-sm text-gray-500">创建时间: {{ formatDate(order.created_at) }}</p>
            </div>
            <div>
              <span :class="getOrderStatusClass(order.status)" class="px-2 py-1 rounded-full text-xs font-medium">
                {{ getOrderStatusText(order.status) }}
              </span>
            </div>
          </div>
          <div class="space-y-2 mb-3">
            <div v-for="item in order.items" :key="item.id" class="flex justify-between text-sm">
              <span>{{ item.product_name || '商品' }} x {{ item.quantity }}</span>
              <span>¥{{ (item.unit_price * item.quantity).toFixed(2) }}</span>
            </div>
          </div>
          <div class="flex justify-between items-center pt-3 border-t">
            <div class="font-medium">总计: ¥{{ order.total_amount.toFixed(2) }}</div>
            <div class="flex space-x-2">
              <button class="btn btn-secondary text-sm" @click="viewOrder(order.id)">查看详情</button>
              <button v-if="order.status === 'delivered'" class="btn btn-primary text-sm" @click="buyAgain(order)">再次购买</button>
            </div>
          </div>
        </div>
      </div>
    </div>
    
    <!-- 收藏列表 -->
    <div v-if="activeTab === 'favorites'" class="bg-white rounded-lg shadow-md p-6">
      <h2 class="text-xl font-medium mb-4">收藏列表</h2>
      
      <div v-if="favorites.length === 0" class="text-center py-10 text-gray-500">
        <p>您还没有收藏商品</p>
        <router-link to="/products" class="text-primary hover:underline mt-2 inline-block">去收藏</router-link>
      </div>
      
      <div v-else class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
        <div v-for="favorite in favorites" :key="favorite.id" class="card">
          <!-- favorite.product might be null if product deleted -->
          <div v-if="favorite.product">
            <router-link :to="`/product/${favorite.product.id}`" class="block">
                <div class="h-48 bg-gray-200 flex items-center justify-center overflow-hidden">
                <img v-if="favorite.product.images && favorite.product.images.length > 0" :src="favorite.product.images[0]" :alt="favorite.product.name" class="object-cover w-full h-full">
                <div v-else class="text-gray-400">暂无图片</div>
                </div>
                <div class="p-4">
                <h3 class="text-lg font-medium mb-2 truncate" :title="favorite.product.name">{{ favorite.product.name }}</h3>
                <div class="flex items-center mb-2">
                    <!-- Rating stars mock -->
                    <div class="flex text-yellow-500 text-xs">
                        <span v-for="i in 5" :key="i">
                            <svg v-if="i <= Math.round(favorite.product.rating || 0)" class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20"><path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z"></path></svg>
                            <svg v-else class="w-4 h-4 text-gray-300" fill="currentColor" viewBox="0 0 20 20"><path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z"></path></svg>
                        </span>
                    </div>
                    <span class="ml-2 text-gray-500 text-sm">({{ favorite.product.review_count || 0 }})</span>
                </div>
                <div class="flex justify-between items-center">
                    <span class="text-xl font-bold text-primary">¥{{ favorite.product.price.toFixed(2) }}</span>
                    <button class="btn btn-primary text-sm px-3 py-1" @click.prevent="removeFavorite(favorite.id)">
                    取消收藏
                    </button>
                </div>
                </div>
            </router-link>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { apiService } from '../services/api';

export default {
  name: 'ProfilePage',
  data() {
    return {
      activeTab: 'profile',
      userInfo: {
        username: '',
        email: '',
        full_name: '',
        phone: '',
        address: ''
      },
      orders: [],
      favorites: [],
      loading: false
    }
  },
  created() {
    this.fetchUserInfo();
    this.fetchOrders();
    this.fetchFavorites();
  },
  methods: {
    async fetchUserInfo() {
        try {
            const response = await apiService.getProfile();
            this.userInfo = response.user;
        } catch (error) {
            console.error('获取用户信息失败:', error);
        }
    },
    async fetchOrders() {
        try {
            const response = await apiService.getOrders();
            this.orders = response.orders;
        } catch (error) {
            console.error('获取订单失败:', error);
        }
    },
    async fetchFavorites() {
        try {
            const response = await apiService.getFavorites();
            this.favorites = response.favorites;
        } catch (error) {
            console.error('获取收藏列表失败:', error);
        }
    },
    async updateProfile() {
      try {
          const response = await apiService.updateProfile(this.userInfo);
          this.userInfo = response.user;
          alert('信息更新成功');
      } catch (error) {
          console.error('更新失败:', error);
          alert('更新失败: ' + (error.response?.data?.message || '未知错误'));
      }
    },
    async removeFavorite(favoriteId) {
      if (confirm('确定要取消收藏该商品吗？')) {
        try {
            await apiService.removeFavorite(favoriteId);
            this.favorites = this.favorites.filter(fav => fav.id !== favoriteId);
            // alert('取消收藏成功'); // 可选，避免打扰用户
        } catch (error) {
            console.error('取消收藏失败:', error);
            alert('取消收藏失败');
        }
      }
    },
    formatDate(dateString) {
        if (!dateString) return '';
        const date = new Date(dateString);
        return date.toLocaleString('zh-CN');
    },
    getOrderStatusText(status) {
        const statusMap = {
            'pending': '待付款',
            'paid': '已付款',
            'shipped': '已发货',
            'delivered': '已送达',
            'cancelled': '已取消'
        };
        return statusMap[status] || status;
    },
    getOrderStatusClass(status) {
        const classMap = {
            'pending': 'bg-yellow-100 text-yellow-800',
            'paid': 'bg-blue-100 text-blue-800',
            'shipped': 'bg-purple-100 text-purple-800',
            'delivered': 'bg-green-100 text-green-800',
            'cancelled': 'bg-red-100 text-red-800'
        };
        return classMap[status] || 'bg-gray-100 text-gray-800';
    },
    viewOrder(orderId) {
        // Implement view order detail logic or navigation
        // For now, maybe just alert or navigate if we have detail page
        // this.$router.push(`/orders/${orderId}`); // Assuming we have this route
        console.log('View order:', orderId);
    },
    buyAgain(order) {
        // Simple implementation: add items to cart and redirect
        // For now just console log as cart logic might be complex
        console.log('Buy again:', order);
        alert('功能开发中...');
    }
  }
}
</script>
