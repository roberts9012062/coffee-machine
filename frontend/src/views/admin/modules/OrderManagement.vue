<template>
  <div class="space-y-6">
    <!-- 页面标题 -->
    <div class="flex flex-col sm:flex-row sm:justify-between sm:items-center gap-4">
      <h2 class="text-3xl font-bold text-content">订单管理</h2>
    </div>

    <!-- 筛选区域 -->
    <div class="bg-container rounded-2xl shadow-md p-6">
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <!-- 搜索框 -->
        <div class="lg:col-span-2">
          <label class="block text-sm font-medium text-content mb-2">搜索订单</label>
          <input
            v-model="searchQuery"
            @input="handleSearch"
            type="text"
            placeholder="搜索订单号、用户名..."
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
        </div>

        <!-- 订单状态筛选 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">订单状态</label>
          <select
            v-model="statusFilter"
            @change="fetchOrders"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          >
            <option value="">全部状态</option>
            <option value="pending">待付款</option>
            <option value="paid">已付款</option>
            <option value="shipped">已发货</option>
            <option value="completed">已完成</option>
            <option value="cancelled">已取消</option>
            <option value="refunded">已退款</option>
          </select>
        </div>

        <!-- 日期范围 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">日期范围</label>
          <select
            v-model="dateRange"
            @change="fetchOrders"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          >
            <option value="">全部时间</option>
            <option value="today">今天</option>
            <option value="week">最近一周</option>
            <option value="month">最近一月</option>
          </select>
        </div>
      </div>
    </div>

    <!-- 订单列表 -->
    <div class="bg-container rounded-2xl shadow-md overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full">
          <thead class="bg-surface border-b border-divider">
            <tr>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">订单号</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">用户</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">商品</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">金额</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">状态</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">下单时间</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">操作</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-divider">
            <tr v-for="order in orders" :key="order.id" class="hover:bg-surface transition-colors duration-150">
              <td class="px-6 py-4 whitespace-nowrap">
                <span class="text-sm font-mono text-primary">#{{ order.id }}</span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <div class="text-sm text-content">{{ order.user?.username || '未知用户' }}</div>
                <div class="text-xs text-muted">{{ order.user?.email || '' }}</div>
              </td>
              <td class="px-6 py-4">
                <div class="text-sm text-content max-w-xs">
                  <div v-for="(item, index) in order.items?.slice(0, 2)" :key="index" class="truncate">
                    {{ item.product?.name || '商品' }} × {{ item.quantity }}
                  </div>
                  <div v-if="order.items?.length > 2" class="text-xs text-muted">
                    等 {{ order.items.length }} 件商品
                  </div>
                </div>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <div class="text-sm font-semibold text-content">{{ formatCurrency(order.total_amount) }}</div>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <span :class="['px-3 py-1 text-xs font-medium rounded-full', getStatusClass(order.status)]">
                  {{ getStatusText(order.status) }}
                </span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <div class="text-sm text-content">{{ formatDate(order.created_at) }}</div>
              </td>
              <td class="px-6 py-4 whitespace-nowrap text-sm">
                <div class="flex items-center gap-2">
                  <button
                    @click="viewOrderDetail(order)"
                    class="text-primary hover:text-primary-dark transition-colors duration-150"
                    title="查看详情"
                  >
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/>
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"/>
                    </svg>
                  </button>
                  <button
                    v-if="order.status === 'paid'"
                    @click="updateOrderStatus(order, 'shipped')"
                    class="text-success hover:text-success-dark transition-colors duration-150"
                    title="标记发货"
                  >
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/>
                    </svg>
                  </button>
                  <button
                    v-if="['pending', 'paid'].includes(order.status)"
                    @click="confirmCancelOrder(order)"
                    class="text-error hover:text-error-dark transition-colors duration-150"
                    title="取消订单"
                  >
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
                    </svg>
                  </button>
                </div>
              </td>
            </tr>
            <tr v-if="orders.length === 0">
              <td colspan="7" class="px-6 py-12 text-center text-muted">
                <svg class="w-16 h-16 mx-auto mb-4 text-muted opacity-50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 13V6a2 2 0 00-2-2H6a2 2 0 00-2 2v7m16 0v5a2 2 0 01-2 2H6a2 2 0 01-2-2v-5m16 0h-2.586a1 1 0 00-.707.293l-2.414 2.414a1 1 0 01-.707.293h-3.172a1 1 0 01-.707-.293l-2.414-2.414A1 1 0 006.586 13H4"/>
                </svg>
                <p class="text-lg">暂无订单数据</p>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- 分页 -->
      <div v-if="pagination.totalPages > 1" class="border-t border-divider px-6 py-4">
        <Pagination
          :currentPage="pagination.currentPage"
          :totalPages="pagination.totalPages"
          :total="pagination.total"
          :perPage="pagination.perPage"
          @change="handlePageChange"
          @update:perPage="handlePerPageChange"
        />
      </div>
    </div>

    <!-- 订单详情模态框 -->
    <div v-if="showDetailModal" class="fixed inset-0 bg-black bg-opacity-50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="bg-container rounded-2xl shadow-2xl max-w-3xl w-full max-h-[90vh] overflow-y-auto">
        <div class="sticky top-0 bg-container border-b border-divider px-6 py-4 flex justify-between items-center">
          <h3 class="text-2xl font-bold text-content">订单详情 #{{ selectedOrder?.id }}</h3>
          <button @click="showDetailModal = false" class="text-muted hover:text-content transition-colors">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <div v-if="selectedOrder" class="p-6 space-y-6">
          <!-- 订单基本信息 -->
          <div class="grid grid-cols-2 gap-4">
            <div>
              <span class="text-sm text-muted">订单号：</span>
              <span class="text-sm font-mono text-content">#{{ selectedOrder.id }}</span>
            </div>
            <div>
              <span class="text-sm text-muted">订单状态：</span>
              <span :class="['px-2 py-1 text-xs font-medium rounded', getStatusClass(selectedOrder.status)]">
                {{ getStatusText(selectedOrder.status) }}
              </span>
            </div>
            <div>
              <span class="text-sm text-muted">下单时间：</span>
              <span class="text-sm text-content">{{ formatDate(selectedOrder.created_at) }}</span>
            </div>
            <div>
              <span class="text-sm text-muted">订单金额：</span>
              <span class="text-sm font-semibold text-content">{{ formatCurrency(selectedOrder.total_amount) }}</span>
            </div>
          </div>

          <!-- 用户信息 -->
          <div class="border-t border-divider pt-4">
            <h4 class="text-lg font-semibold text-content mb-3">用户信息</h4>
            <div class="grid grid-cols-2 gap-3">
              <div>
                <span class="text-sm text-muted">用户名：</span>
                <span class="text-sm text-content">{{ selectedOrder.user?.username || '未知' }}</span>
              </div>
              <div>
                <span class="text-sm text-muted">邮箱：</span>
                <span class="text-sm text-content">{{ selectedOrder.user?.email || '未提供' }}</span>
              </div>
            </div>
          </div>

          <!-- 商品列表 -->
          <div class="border-t border-divider pt-4">
            <h4 class="text-lg font-semibold text-content mb-3">商品清单</h4>
            <div class="space-y-3">
              <div v-for="item in selectedOrder.items" :key="item.id" class="flex items-center gap-4 p-3 bg-surface rounded-lg">
                <img
                  v-if="item.product?.images?.[0]"
                  :src="item.product.images[0]"
                  :alt="item.product.name"
                  class="w-16 h-16 object-cover rounded-lg"
                />
                <div class="flex-1">
                  <div class="font-medium text-content">{{ item.product?.name || '商品' }}</div>
                  <div class="text-sm text-muted">{{ formatCurrency(item.price) }} × {{ item.quantity }}</div>
                </div>
                <div class="font-semibold text-content">{{ formatCurrency(item.price * item.quantity) }}</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue';
import { apiService } from '../../../services/api';
import { formatDate, formatCurrency, debounce } from '../../../utils/adminHelpers';
import Pagination from '../../../components/Pagination.vue';

export default {
  name: 'OrderManagement',
  components: { Pagination },
  emits: ['show-message', 'confirm'],
  setup(props, { emit }) {
    const orders = ref([]);
    const searchQuery = ref('');
    const statusFilter = ref('');
    const dateRange = ref('');
    const pagination = ref({
      currentPage: 1,
      totalPages: 1,
      total: 0,
      perPage: 10
    });

    const showDetailModal = ref(false);
    const selectedOrder = ref(null);

    // 获取订单列表
    const fetchOrders = async () => {
      try {
        const params = {
          page: pagination.value.currentPage,
          per_page: pagination.value.perPage,
          search: searchQuery.value,
          status: statusFilter.value,
          date_range: dateRange.value
        };

        const data = await apiService.getOrders(params);
        orders.value = data.orders || [];
        pagination.value = {
          currentPage: data.page || 1,
          totalPages: data.pages || 1,
          total: data.total || 0,
          perPage: data.per_page || 10
        };
      } catch (error) {
        console.error('获取订单失败:', error);
        emit('show-message', '获取订单失败', 'error');
      }
    };

    // 搜索防抖
    const handleSearch = debounce(() => {
      pagination.value.currentPage = 1;
      fetchOrders();
    }, 500);

    // 分页处理
    const handlePageChange = (page) => {
      pagination.value.currentPage = page;
      fetchOrders();
    };

    const handlePerPageChange = (perPage) => {
      pagination.value.perPage = perPage;
      pagination.value.currentPage = 1;
      fetchOrders();
    };

    // 获取状态文本
    const getStatusText = (status) => {
      const statusMap = {
        pending: '待付款',
        paid: '已付款',
        shipped: '已发货',
        completed: '已完成',
        cancelled: '已取消',
        refunded: '已退款'
      };
      return statusMap[status] || status;
    };

    // 获取状态样式
    const getStatusClass = (status) => {
      const classMap = {
        pending: 'bg-surface-warning text-highlight-warning',
        paid: 'bg-surface-info text-highlight-info',
        shipped: 'bg-surface-primary text-highlight-primary',
        completed: 'bg-surface-success text-highlight-success',
        cancelled: 'bg-surface-neutral text-muted',
        refunded: 'bg-surface-error text-highlight-error'
      };
      return classMap[status] || 'bg-surface-neutral text-muted';
    };

    // 查看订单详情
    const viewOrderDetail = (order) => {
      selectedOrder.value = order;
      showDetailModal.value = true;
    };

    // 更新订单状态
    const updateOrderStatus = async (order, newStatus) => {
      try {
        await apiService.updateOrder(order.id, { status: newStatus });
        emit('show-message', '订单状态已更新', 'success');
        fetchOrders();
      } catch (error) {
        console.error('更新订单状态失败:', error);
        emit('show-message', '更新订单状态失败', 'error');
      }
    };

    // 确认取消订单
    const confirmCancelOrder = (order) => {
      emit('confirm', {
        message: `确定要取消订单 #${order.id} 吗？`,
        onConfirm: () => updateOrderStatus(order, 'cancelled')
      });
    };

    onMounted(() => {
      fetchOrders();
    });

    return {
      orders,
      searchQuery,
      statusFilter,
      dateRange,
      pagination,
      showDetailModal,
      selectedOrder,
      fetchOrders,
      handleSearch,
      handlePageChange,
      handlePerPageChange,
      getStatusText,
      getStatusClass,
      viewOrderDetail,
      updateOrderStatus,
      confirmCancelOrder,
      formatDate,
      formatCurrency
    };
  }
};
</script>
