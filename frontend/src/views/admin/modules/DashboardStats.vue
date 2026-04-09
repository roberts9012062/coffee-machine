<template>
  <div class="space-y-6">
    <!-- 页面标题 -->
    <div class="flex items-center justify-between">
      <div>
        <h2 class="text-3xl font-bold text-title flex items-center">
          <svg class="w-8 h-8 mr-3 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"></path>
          </svg>
          数据概览
        </h2>
        <p class="mt-2 text-sm text-muted">系统关键指标一览</p>
      </div>
      <button @click="fetchDashboardData" class="btn btn-secondary flex items-center space-x-2">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"></path>
        </svg>
        <span>刷新数据</span>
      </button>
    </div>
    
    <!-- 统计卡片 -->
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
      <!-- 用户统计 -->
      <div class="group bg-gradient-to-br from-blue-50 to-blue-100 dark:from-blue-900/20 dark:to-blue-800/20 rounded-2xl p-6 border border-blue-200 dark:border-blue-700 shadow-sm hover:shadow-xl transition-all duration-300 transform hover:-translate-y-1">
        <div class="flex items-start justify-between mb-4">
          <div class="flex-1">
            <p class="text-sm font-medium text-blue-600 dark:text-blue-400 mb-1">总用户数</p>
            <h3 class="text-4xl font-bold text-blue-700 dark:text-blue-300 tabular-nums">{{ stats.totalUsers }}</h3>
          </div>
          <div class="w-14 h-14 bg-blue-500 dark:bg-blue-600 rounded-xl flex items-center justify-center shadow-lg group-hover:scale-110 transition-transform duration-300">
            <svg class="w-7 h-7 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4.354a4 4 0 110 5.292M15 21H3v-1a6 6 0 0112 0v1zm0 0h6v-1a6 6 0 00-9-5.197M13 7a4 4 0 11-8 0 4 4 0 018 0z"></path>
            </svg>
          </div>
        </div>
        <div class="flex items-center text-xs text-blue-600 dark:text-blue-400">
          <svg class="w-4 h-4 mr-1" fill="currentColor" viewBox="0 0 20 20">
            <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"></path>
          </svg>
          <span>系统注册用户总数</span>
        </div>
      </div>

      <!-- 商品统计 -->
      <div class="group bg-gradient-to-br from-emerald-50 to-emerald-100 dark:from-emerald-900/20 dark:to-emerald-800/20 rounded-2xl p-6 border border-emerald-200 dark:border-emerald-700 shadow-sm hover:shadow-xl transition-all duration-300 transform hover:-translate-y-1">
        <div class="flex items-start justify-between mb-4">
          <div class="flex-1">
            <p class="text-sm font-medium text-emerald-600 dark:text-emerald-400 mb-1">总商品数</p>
            <h3 class="text-4xl font-bold text-emerald-700 dark:text-emerald-300 tabular-nums">{{ stats.totalProducts }}</h3>
          </div>
          <div class="w-14 h-14 bg-emerald-500 dark:bg-emerald-600 rounded-xl flex items-center justify-center shadow-lg group-hover:scale-110 transition-transform duration-300">
            <svg class="w-7 h-7 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4"></path>
            </svg>
          </div>
        </div>
        <div class="flex items-center text-xs text-emerald-600 dark:text-emerald-400">
          <svg class="w-4 h-4 mr-1" fill="currentColor" viewBox="0 0 20 20">
            <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"></path>
          </svg>
          <span>商品库存总数</span>
        </div>
      </div>

      <!-- 订单统计 -->
      <div class="group bg-gradient-to-br from-violet-50 to-violet-100 dark:from-violet-900/20 dark:to-violet-800/20 rounded-2xl p-6 border border-violet-200 dark:border-violet-700 shadow-sm hover:shadow-xl transition-all duration-300 transform hover:-translate-y-1">
        <div class="flex items-start justify-between mb-4">
          <div class="flex-1">
            <p class="text-sm font-medium text-violet-600 dark:text-violet-400 mb-1">总订单数</p>
            <h3 class="text-4xl font-bold text-violet-700 dark:text-violet-300 tabular-nums">{{ stats.totalOrders }}</h3>
          </div>
          <div class="w-14 h-14 bg-violet-500 dark:bg-violet-600 rounded-xl flex items-center justify-center shadow-lg group-hover:scale-110 transition-transform duration-300">
            <svg class="w-7 h-7 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-3 7h3m-3 4h3m-6-4h.01M9 16h.01"></path>
            </svg>
          </div>
        </div>
        <div class="flex items-center text-xs text-violet-600 dark:text-violet-400">
          <svg class="w-4 h-4 mr-1" fill="currentColor" viewBox="0 0 20 20">
            <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"></path>
          </svg>
          <span>累计订单总量</span>
        </div>
      </div>

      <!-- 评价统计 -->
      <div class="group bg-gradient-to-br from-amber-50 to-amber-100 dark:from-amber-900/20 dark:to-amber-800/20 rounded-2xl p-6 border border-amber-200 dark:border-amber-700 shadow-sm hover:shadow-xl transition-all duration-300 transform hover:-translate-y-1">
        <div class="flex items-start justify-between mb-4">
          <div class="flex-1">
            <p class="text-sm font-medium text-amber-600 dark:text-amber-400 mb-1">总评价数</p>
            <h3 class="text-4xl font-bold text-amber-700 dark:text-amber-300 tabular-nums">{{ stats.totalReviews }}</h3>
          </div>
          <div class="w-14 h-14 bg-amber-500 dark:bg-amber-600 rounded-xl flex items-center justify-center shadow-lg group-hover:scale-110 transition-transform duration-300">
            <svg class="w-7 h-7 text-white" fill="currentColor" viewBox="0 0 24 24">
              <path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"></path>
            </svg>
          </div>
        </div>
        <div class="flex items-center text-xs text-amber-600 dark:text-amber-400">
          <svg class="w-4 h-4 mr-1" fill="currentColor" viewBox="0 0 20 20">
            <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"></path>
          </svg>
          <span>用户评价反馈数</span>
        </div>
      </div>
    </div>
    
    <!-- 最近订单 -->
    <div class="bg-container rounded-2xl shadow-md border border-border-light overflow-hidden">
      <div class="px-6 py-5 border-b border-border-light bg-secondary-light">
        <div class="flex items-center justify-between">
          <div class="flex items-center">
            <svg class="w-6 h-6 text-primary mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-3 7h3m-3 4h3m-6-4h.01M9 16h.01"></path>
            </svg>
            <h3 class="text-xl font-bold text-title">最近订单</h3>
            <span class="ml-3 px-3 py-1 bg-primary text-white text-xs font-semibold rounded-full">{{ recentOrders.length }}</span>
          </div>
          <button @click="$emit('navigate', 'orders')" class="text-sm text-primary hover:text-primary-hover font-medium flex items-center group">
            查看全部
            <svg class="w-4 h-4 ml-1 group-hover:translate-x-1 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"></path>
            </svg>
          </button>
        </div>
      </div>
      
      <div v-if="recentOrders.length === 0" class="px-6 py-16 text-center">
        <svg class="w-20 h-20 mx-auto text-muted opacity-30 mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path>
        </svg>
        <p class="text-muted text-lg">暂无订单数据</p>
      </div>
      
      <div v-else class="overflow-x-auto">
        <table class="min-w-full divide-y divide-border-light">
          <thead class="bg-table-header">
            <tr>
              <th class="px-6 py-4 text-left text-xs font-semibold text-muted uppercase tracking-wider">订单号</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-muted uppercase tracking-wider">客户信息</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-muted uppercase tracking-wider">订单金额</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-muted uppercase tracking-wider">订单状态</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-muted uppercase tracking-wider">创建时间</th>
            </tr>
          </thead>
          <tbody class="bg-container divide-y divide-border-light">
            <tr v-for="order in recentOrders" :key="order.id" class="hover:bg-secondary-light transition-all duration-150 group">
              <td class="px-6 py-4 whitespace-nowrap">
                <span class="text-sm font-mono font-semibold text-primary group-hover:text-primary-hover">#{{ order.id }}</span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <div class="flex items-center">
                  <div class="w-8 h-8 rounded-full bg-gradient-to-br from-blue-400 to-blue-600 flex items-center justify-center text-white font-semibold text-sm mr-3">
                    {{ (order.user?.username || 'U').charAt(0).toUpperCase() }}
                  </div>
                  <div class="text-sm font-medium text-title">{{ order.user?.username || '未知用户' }}</div>
                </div>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <div class="text-sm font-bold text-title">¥{{ order.total_amount.toFixed(2) }}</div>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <span :class="['px-3 py-1 inline-flex text-xs leading-5 font-bold rounded-full', getOrderStatusClass(order.status)]">
                  {{ getOrderStatusText(order.status) }}
                </span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <div class="text-sm text-muted flex items-center">
                  <svg class="w-4 h-4 mr-1.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"></path>
                  </svg>
                  {{ formatDate(order.created_at) }}
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue';
import { apiService } from '../../../services/api';
import { formatDate, formatOrderStatus } from '../../../utils/adminHelpers';

export default {
  name: 'DashboardStats',
  emits: ['show-message', 'navigate'],
  setup(props, { emit }) {
    const stats = ref({
      totalUsers: 0,
      totalProducts: 0,
      totalOrders: 0,
      totalReviews: 0
    });
    const recentOrders = ref([]);

    const fetchDashboardData = async () => {
      try {
        const data = await apiService.getDashboardStats();
        stats.value = {
          totalUsers: data.users?.total || 0,
          totalProducts: data.products?.total || 0,
          totalOrders: data.orders?.total || 0,
          totalReviews: data.reviews?.total || 0
        };
        recentOrders.value = data.recent_orders || [];
      } catch (error) {
        console.error('获取统计数据失败:', error);
        emit('show-message', '获取统计数据失败', 'error');
      }
    };

    const getOrderStatusText = (status) => {
      const statusMap = {
        pending: '待付款',
        paid: '已付款',
        shipped: '已发货',
        delivered: '已送达',
        cancelled: '已取消'
      };
      return statusMap[status] || status;
    };

    const getOrderStatusClass = (status) => {
      const result = formatOrderStatus(status);
      return result.class;
    };

    onMounted(() => {
      fetchDashboardData();
    });

    return {
      stats,
      recentOrders,
      fetchDashboardData,
      getOrderStatusText,
      getOrderStatusClass,
      formatDate
    };
  }
};
</script>
