<template>
  <div class="space-y-6">
    <!-- 页面标题 -->
    <div class="flex flex-col sm:flex-row sm:justify-between sm:items-center gap-4">
      <h2 class="text-3xl font-bold text-content">购物车管理</h2>
    </div>

    <!-- 搜索栏 -->
    <div class="bg-container rounded-xl shadow-md p-4">
      <div class="flex flex-col sm:flex-row gap-4">
        <div class="flex-1">
          <input
            v-model="userIdFilter"
            @input="handleFilter"
            type="number"
            placeholder="按用户ID筛选..."
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
        </div>
      </div>
    </div>

    <!-- 购物车列表 -->
    <div class="bg-container rounded-2xl shadow-md overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full">
          <thead class="bg-surface border-b border-divider">
            <tr>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">购物车ID</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">用户ID</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">用户名</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">商品数量</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">总金额</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">更新时间</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">操作</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-divider">
            <tr v-for="cart in carts" :key="cart.id" class="hover:bg-surface transition-colors duration-150">
              <td class="px-6 py-4 whitespace-nowrap">
                <span class="text-sm font-semibold text-primary">#{{ cart.id }}</span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <span class="text-sm text-content">#{{ cart.user_id }}</span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <span class="text-sm text-content">{{ cart.username || '-' }}</span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <span class="text-sm text-content">{{ cart.items?.length || 0 }}</span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <span class="text-sm font-medium text-primary">¥{{ calculateTotal(cart) }}</span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <span class="text-sm text-muted">{{ formatDate(cart.updated_at) }}</span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap text-sm">
                <div class="flex items-center gap-2">
                  <button
                    @click="viewCartDetails(cart)"
                    class="text-primary hover:text-primary-dark transition-colors duration-150"
                    title="查看详情"
                  >
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/>
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"/>
                    </svg>
                  </button>
                </div>
              </td>
            </tr>
            <tr v-if="carts.length === 0">
              <td colspan="7" class="px-6 py-12 text-center text-muted">
                <svg class="w-16 h-16 mx-auto mb-4 text-muted opacity-50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 11-4 0 2 2 0 014 0z"/>
                </svg>
                <p class="text-lg">暂无购物车数据</p>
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

    <!-- 购物车详情模态框 -->
    <div v-if="showDetailsModal" class="fixed inset-0 bg-black bg-opacity-50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="bg-container rounded-2xl shadow-2xl max-w-4xl w-full max-h-[90vh] overflow-y-auto">
        <div class="border-b border-divider px-6 py-4 flex justify-between items-center sticky top-0 bg-container z-10">
          <h3 class="text-2xl font-bold text-content">购物车详情 #{{ selectedCart?.id }}</h3>
          <button @click="closeDetailsModal" class="text-muted hover:text-content transition-colors">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <div class="p-6 space-y-6" v-if="selectedCart">
          <!-- 用户信息 -->
          <div class="bg-surface rounded-lg p-4">
            <h4 class="text-lg font-semibold text-content mb-3">用户信息</h4>
            <div class="grid grid-cols-2 gap-4">
              <div>
                <span class="text-sm text-muted">用户ID：</span>
                <span class="text-sm text-content">#{{ selectedCart.user_id }}</span>
              </div>
              <div>
                <span class="text-sm text-muted">用户名：</span>
                <span class="text-sm text-content">{{ selectedCart.username || '-' }}</span>
              </div>
            </div>
          </div>

          <!-- 商品列表 -->
          <div>
            <h4 class="text-lg font-semibold text-content mb-3">商品列表</h4>
            <div class="space-y-3">
              <div v-for="item in selectedCart.items" :key="item.id" class="bg-surface rounded-lg p-4">
                <div class="flex justify-between items-start gap-4">
                  <div class="flex-1">
                    <h5 class="font-medium text-content">{{ item.product_name }}</h5>
                    <p class="text-sm text-muted mt-1">商品ID: #{{ item.product_id }}</p>
                  </div>
                  <div class="text-right">
                    <div class="text-sm text-muted">单价</div>
                    <div class="text-lg font-semibold text-primary">¥{{ item.price }}</div>
                  </div>
                  <div class="text-right">
                    <div class="text-sm text-muted">数量</div>
                    <div class="text-lg font-semibold text-content">× {{ item.quantity }}</div>
                  </div>
                  <div class="text-right">
                    <div class="text-sm text-muted">小计</div>
                    <div class="text-lg font-semibold text-primary">¥{{ (item.price * item.quantity).toFixed(2) }}</div>
                  </div>
                  <button
                    @click="confirmDeleteItem(item)"
                    class="text-error hover:text-error-dark transition-colors duration-150"
                    title="删除商品"
                  >
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"/>
                    </svg>
                  </button>
                </div>
              </div>
              <div v-if="!selectedCart.items || selectedCart.items.length === 0" class="text-center py-8 text-muted">
                购物车为空
              </div>
            </div>
          </div>

          <!-- 总计 -->
          <div class="bg-surface rounded-lg p-4">
            <div class="flex justify-between items-center">
              <span class="text-lg font-semibold text-content">总计</span>
              <span class="text-2xl font-bold text-primary">¥{{ calculateTotal(selectedCart) }}</span>
            </div>
          </div>
        </div>

        <div class="border-t border-divider px-6 py-4 flex justify-end sticky bottom-0 bg-container">
          <button
            @click="closeDetailsModal"
            class="px-6 py-2.5 bg-primary text-white rounded-lg hover:bg-primary-dark transition-all duration-200 shadow-md hover:shadow-lg"
          >
            关闭
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue';
import { apiService } from '../../../services/api';
import { formatDate } from '../../../utils/adminHelpers';
import Pagination from '../../../components/Pagination.vue';

export default {
  name: 'CartManagement',
  components: { Pagination },
  emits: ['show-message', 'confirm'],
  setup(props, { emit }) {
    const carts = ref([]);
    const showDetailsModal = ref(false);
    const selectedCart = ref(null);
    const userIdFilter = ref('');
    const pagination = ref({
      currentPage: 1,
      totalPages: 1,
      total: 0,
      perPage: 10
    });

    // 计算总金额
    const calculateTotal = (cart) => {
      if (!cart.items || cart.items.length === 0) return '0.00';
      const total = cart.items.reduce((sum, item) => sum + (item.price * item.quantity), 0);
      return total.toFixed(2);
    };

    // 获取购物车列表
    const fetchCarts = async () => {
      try {
        const params = {
          page: pagination.value.currentPage,
          per_page: pagination.value.perPage
        };
        
        if (userIdFilter.value) {
          params.user_id = userIdFilter.value;
        }

        const data = await apiService.getAdminCarts(params);
        carts.value = data.carts || [];
        pagination.value = {
          currentPage: data.current_page || 1,
          totalPages: data.pages || 1,
          total: data.total || 0,
          perPage: pagination.value.perPage
        };
      } catch (error) {
        console.error('获取购物车列表失败:', error);
        emit('show-message', '获取购物车列表失败', 'error');
      }
    };

    // 筛选
    const handleFilter = () => {
      pagination.value.currentPage = 1;
      fetchCarts();
    };

    // 分页处理
    const handlePageChange = (page) => {
      pagination.value.currentPage = page;
      fetchCarts();
    };

    const handlePerPageChange = (perPage) => {
      pagination.value.perPage = perPage;
      pagination.value.currentPage = 1;
      fetchCarts();
    };

    // 查看购物车详情
    const viewCartDetails = (cart) => {
      selectedCart.value = cart;
      showDetailsModal.value = true;
    };

    // 关闭详情模态框
    const closeDetailsModal = () => {
      showDetailsModal.value = false;
      selectedCart.value = null;
    };

    // 确认删除购物车商品
    const confirmDeleteItem = (item) => {
      emit('confirm', {
        message: `确定要从购物车中删除“${item.product_name}”吗？`,
        onConfirm: () => deleteCartItem(item.id)
      });
    };

    // 删除购物车商品
    const deleteCartItem = async (itemId) => {
      try {
        await apiService.deleteAdminCartItem(itemId);
        emit('show-message', '商品删除成功', 'success');
        closeDetailsModal();
        fetchCarts();
      } catch (error) {
        console.error('删除购物车商品失败:', error);
        emit('show-message', '删除购物车商品失败', 'error');
      }
    };

    onMounted(() => {
      fetchCarts();
    });

    return {
      carts,
      showDetailsModal,
      selectedCart,
      userIdFilter,
      pagination,
      formatDate,
      calculateTotal,
      handleFilter,
      handlePageChange,
      handlePerPageChange,
      fetchCarts,
      viewCartDetails,
      closeDetailsModal,
      confirmDeleteItem,
      deleteCartItem
    };
  }
};
</script>
