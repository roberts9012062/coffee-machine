<template>
  <div class="container mx-auto px-4 py-8">
    <h1 class="text-2xl font-bold mb-6">我的订单</h1>
    
    <!-- 订单列表 -->
    <div class="space-y-6">
      <div v-if="orders.length === 0" class="bg-white rounded-lg shadow-md p-8 text-center">
        <div class="w-16 h-16 bg-gray-100 rounded-full flex items-center justify-center mx-auto mb-4">
          <svg class="w-8 h-8 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"></path>
          </svg>
        </div>
        <h3 class="text-lg font-medium text-gray-900 mb-2">您还没有订单</h3>
        <p class="text-gray-500 mb-4">去浏览商品，开始您的购物之旅吧！</p>
        <router-link to="/products" class="btn btn-primary">
          去购物
        </router-link>
      </div>
      
      <div v-for="order in orders" :key="order.id" class="bg-white rounded-lg shadow-md p-6">
        <div class="flex flex-col md:flex-row md:justify-between mb-4 pb-4 border-b">
          <div>
            <h2 class="text-xl font-bold">订单 #{{ order.id }}</h2>
            <p class="text-gray-500">下单时间: {{ formatDate(order.created_at) }}</p>
          </div>
          <div class="mt-4 md:mt-0">
            <div class="flex items-center space-x-4">
              <span class="text-lg font-medium">总计: ¥{{ order.total_amount.toFixed(2) }}</span>
              <span :class="['px-3 py-1 rounded-full text-sm font-medium', getStatusClass(order.status)]">
                {{ getStatusText(order.status) }}
              </span>
            </div>
          </div>
        </div>
        
        <!-- 订单项 -->
        <div class="space-y-4 mb-4">
          <div v-for="item in order.items" :key="item.id" class="flex space-x-4">
            <div class="w-24 h-24 bg-gray-100 rounded-md flex items-center justify-center">
              <img v-if="item.product && item.product.images && item.product.images.length > 0" :src="item.product.images[0]" :alt="item.product.name" class="w-full h-full object-cover rounded-md">
              <div v-else class="text-gray-400">无图片</div>
            </div>
            <div class="flex-1">
              <h3 class="font-medium">{{ item.product ? item.product.name : '商品已下架' }}</h3>
              <p class="text-gray-500 text-sm">¥{{ item.unit_price.toFixed(2) }} × {{ item.quantity }}</p>
              <p class="text-primary font-medium">小计: ¥{{ (item.unit_price * item.quantity).toFixed(2) }}</p>
            </div>
          </div>
        </div>
        
        <!-- 订单信息 -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <h3 class="font-medium mb-2">收货信息</h3>
            <p class="text-gray-600">{{ order.shipping_address }}</p>
            <p class="text-gray-600">{{ order.contact_phone }}</p>
          </div>
          <div>
            <h3 class="font-medium mb-2">支付方式</h3>
            <p class="text-gray-600">{{ getPaymentMethodText(order.payment_method) }}</p>
            <p class="text-gray-600" v-if="order.tracking_number">
              物流单号: {{ order.tracking_number }}
            </p>
          </div>
        </div>
        
        <!-- 操作按钮 -->
        <div class="mt-6 flex justify-end space-x-2">
          <button class="btn btn-secondary" @click="viewOrderDetails(order.id)">
            查看详情
          </button>
          <button v-if="order.status === 'pending'" class="btn btn-primary" @click="payOrder(order.id)">
            去支付
          </button>
          <button v-if="order.status === 'delivered'" class="btn btn-success" @click="confirmReceipt(order.id)">
            确认收货
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { apiService } from '../services/api';

export default {
  name: 'OrdersPage',
  data() {
    return {
      orders: []
    };
  },
  mounted() {
    this.fetchOrders();
  },
  methods: {
    async fetchOrders() {
      try {
        const data = await apiService.getOrders();
        this.orders = data.orders || [];
      } catch (error) {
        console.error('获取订单失败:', error);
        alert('获取订单失败: ' + (error.response?.data?.message || '未知错误'));
      }
    },
    viewOrderDetails(orderId) {
      // 跳转到订单详情页
      alert('查看订单详情: ' + orderId);
    },
    payOrder(orderId) {
      // 跳转到支付页面
      alert('去支付订单: ' + orderId);
    },
    confirmReceipt(orderId) {
      // 确认收货
      alert('确认收货: ' + orderId);
    },
    formatDate(dateString) {
      const date = new Date(dateString);
      return date.toLocaleString('zh-CN');
    },
    getStatusText(status) {
      const statusMap = {
        pending: '待付款',
        paid: '已付款',
        shipped: '已发货',
        delivered: '已送达',
        cancelled: '已取消'
      };
      return statusMap[status] || status;
    },
    getStatusClass(status) {
      const classMap = {
        pending: 'bg-yellow-100 text-yellow-800',
        paid: 'bg-blue-100 text-blue-800',
        shipped: 'bg-purple-100 text-purple-800',
        delivered: 'bg-green-100 text-green-800',
        cancelled: 'bg-red-100 text-red-800'
      };
      return classMap[status] || 'bg-gray-100 text-gray-800';
    },
    getPaymentMethodText(method) {
      const methodMap = {
        wechat: '微信支付',
        alipay: '支付宝',
        card: '银行卡支付',
        cash: '货到付款'
      };
      return methodMap[method] || method;
    }
  }
};
</script>
