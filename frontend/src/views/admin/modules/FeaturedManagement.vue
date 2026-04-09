<template>
  <div>
    <div class="flex justify-between items-center mb-6">
      <h2 class="text-2xl font-bold text-title">热门推荐管理</h2>
      <button @click="openAddModal" class="btn btn-primary">添加推荐项</button>
    </div>
    
    <div class="bg-container rounded-lg shadow overflow-hidden">
      <table class="min-w-full divide-y divide-border-light">
        <thead class="bg-table-header">
          <tr>
            <th class="px-6 py-3 text-left text-xs font-medium text-muted uppercase tracking-wider">排序</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-muted uppercase tracking-wider">图片</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-muted uppercase tracking-wider">标题/商品名</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-muted uppercase tracking-wider">链接</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-muted uppercase tracking-wider">有效期/状态</th>
            <th class="px-6 py-3 text-right text-xs font-medium text-muted uppercase tracking-wider">操作</th>
          </tr>
        </thead>
        <tbody class="bg-container divide-y divide-border-light">
          <tr v-for="item in featuredItems" :key="item.id" class="hover:bg-secondary-light" :class="{'bg-secondary-light opacity-75': !item.is_active}">
            <td class="px-6 py-4 whitespace-nowrap text-sm text-muted">{{ item.sort_order }}</td>
            <td class="px-6 py-4 whitespace-nowrap">
              <div class="h-12 w-12 bg-secondary-light rounded overflow-hidden">
                <img v-if="item.image_url || (item.product && item.product.images && item.product.images.length > 0)" 
                     :src="item.image_url || item.product.images[0]" 
                     class="w-full h-full object-cover">
                <div v-else class="w-full h-full flex items-center justify-center text-xs text-muted">无图</div>
              </div>
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-title">
              {{ item.title || item.product?.name }}
              <span v-if="item.product" class="ml-2 text-xs text-muted bg-secondary-light px-1 rounded">商品</span>
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-muted max-w-xs truncate" 
                :title="item.link_url || (item.product ? `/product/${item.product.id}` : '')">
              {{ item.link_url || (item.product ? `/product/${item.product.id}` : '-') }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-xs text-muted">
              <div v-if="!item.is_active" class="text-error font-bold">已禁用</div>
              <div v-else class="text-success">启用中</div>
              <div class="mt-1 text-muted">
                <div v-if="item.start_time">起: {{ formatDate(item.start_time) }}</div>
                <div v-if="item.end_time">止: {{ formatDate(item.end_time) }}</div>
              </div>
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-right text-sm font-medium">
              <button class="text-primary hover:underline mr-3" @click="edit(item)" :disabled="deletingId === item.id">编辑</button>
              <button 
                class="text-error hover:underline" 
                @click="remove(item)"
                :disabled="deletingId === item.id"
                :class="{'opacity-50 cursor-not-allowed': deletingId === item.id}"
              >
                {{ deletingId === item.id ? '移除中...' : '移除' }}
              </button>
            </td>
          </tr>
        </tbody>
      </table>
      <div v-if="featuredItems.length === 0" class="text-center py-8 text-muted">
        暂无推荐项，请添加
      </div>
    </div>
    
    <!-- 分页 -->
    <Pagination
      :currentPage="pagination.currentPage"
      :totalPages="pagination.totalPages"
      :total="pagination.total"
      :perPage="pagination.perPage"
      @change="handlePageChange"
      @update:perPage="handlePerPageChange"
    />

    <!-- 编辑推荐项模态框 -->
    <div v-if="showEditModal" class="fixed inset-0 bg-black bg-opacity-50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="bg-container rounded-2xl shadow-2xl max-w-2xl w-full max-h-[90vh] overflow-y-auto">
        <div class="sticky top-0 bg-container border-b border-divider px-6 py-4 flex justify-between items-center">
          <h3 class="text-2xl font-bold text-content">编辑推荐项</h3>
          <button @click="closeModal" class="text-muted hover:text-content transition-colors">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <div class="p-6 space-y-6">
          <!-- 商品信息（只读显示） -->
          <div v-if="featuredForm.product">
            <label class="block text-sm font-medium text-content mb-2">关联商品</label>
            <div class="flex items-center gap-4 p-4 bg-surface rounded-lg border border-divider">
              <img 
                v-if="featuredForm.product.images && featuredForm.product.images.length > 0" 
                :src="featuredForm.product.images[0]" 
                class="w-16 h-16 object-cover rounded"
              />
              <div>
                <div class="font-medium text-content">{{ featuredForm.product.name }}</div>
                <div class="text-sm text-muted">ID: {{ featuredForm.product.id }}</div>
              </div>
            </div>
          </div>

          <!-- 排序 -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">排序 *</label>
            <input
              v-model.number="featuredForm.sort_order"
              type="number"
              min="0"
              placeholder="数值越小越靠前"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
            />
          </div>

          <!-- 状态 -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">状态 *</label>
            <select
              v-model="featuredForm.is_active"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
            >
              <option :value="true">启用</option>
              <option :value="false">禁用</option>
            </select>
          </div>

          <!-- 开始时间 -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">开始时间（可选）</label>
            <input
              v-model="featuredForm.start_time"
              type="datetime-local"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
            />
            <p class="text-xs text-muted mt-1">留空表示立即生效</p>
          </div>

          <!-- 结束时间 -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">结束时间（可选）</label>
            <input
              v-model="featuredForm.end_time"
              type="datetime-local"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
            />
            <p class="text-xs text-muted mt-1">留空表示永久有效</p>
          </div>
        </div>

        <div class="border-t border-divider px-6 py-4 flex justify-end gap-3">
          <button
            @click="closeModal"
            class="px-6 py-2.5 border border-divider text-content rounded-lg hover:bg-surface transition-all duration-200"
          >
            取消
          </button>
          <button
            @click="saveFeatured"
            class="px-6 py-2.5 bg-primary text-white rounded-lg hover:bg-primary-dark transition-all duration-200 shadow-md hover:shadow-lg"
          >
            保存
          </button>
        </div>
      </div>
    </div>

    <!-- 添加推荐项模态框 -->
    <div v-if="showAddModal" class="fixed inset-0 bg-black bg-opacity-50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="bg-container rounded-2xl shadow-2xl max-w-4xl w-full max-h-[90vh] overflow-hidden flex flex-col">
        <div class="sticky top-0 bg-container border-b border-divider px-6 py-4 flex justify-between items-center">
          <h3 class="text-2xl font-bold text-content">添加推荐项</h3>
          <button @click="closeAddModal" class="text-muted hover:text-content transition-colors">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <!-- 搜索栏 -->
        <div class="px-6 py-4 border-b border-divider">
          <input
            v-model="productSearchQuery"
            type="text"
            placeholder="搜索商品名称..."
            @input="handleProductSearch"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
        </div>

        <!-- 商品列表 -->
        <div class="flex-1 overflow-y-auto p-6">
          <div v-if="loadingProducts" class="flex justify-center items-center py-12">
            <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
          </div>
          
          <div v-else-if="availableProducts.length === 0" class="text-center py-12 text-muted">
            <svg class="w-16 h-16 mx-auto mb-4 text-muted opacity-50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 13V6a2 2 0 00-2-2H6a2 2 0 00-2 2v7m16 0v5a2 2 0 01-2 2H6a2 2 0 01-2-2v-5m16 0h-2.586a1 1 0 00-.707.293l-2.414 2.414a1 1 0 01-.707.293h-3.172a1 1 0 01-.707-.293l-2.414-2.414A1 1 0 006.586 13H4"/>
            </svg>
            <p class="text-lg">{{ productSearchQuery ? '未找到匹配的商品' : '暂无可添加的商品' }}</p>
          </div>

          <div v-else class="grid grid-cols-1 gap-3">
            <div
              v-for="product in availableProducts"
              :key="product.id"
              @click="toggleProductSelection(product.id)"
              :class="[
                'flex items-center gap-4 p-4 rounded-lg border-2 cursor-pointer transition-all duration-200',
                selectedProductIds.includes(product.id)
                  ? 'border-primary bg-primary bg-opacity-10'
                  : 'border-divider hover:border-primary hover:bg-surface'
              ]"
            >
              <div class="flex-shrink-0">
                <div
                  :class="[
                    'w-5 h-5 rounded border-2 flex items-center justify-center transition-colors',
                    selectedProductIds.includes(product.id)
                      ? 'border-primary bg-primary'
                      : 'border-divider'
                  ]"
                >
                  <svg
                    v-if="selectedProductIds.includes(product.id)"
                    class="w-3 h-3 text-white"
                    fill="currentColor"
                    viewBox="0 0 20 20"
                  >
                    <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"/>
                  </svg>
                </div>
              </div>
              
              <img
                v-if="product.images && product.images.length > 0"
                :src="product.images[0]"
                :alt="product.name"
                class="w-16 h-16 object-cover rounded"
              />
              <div v-else class="w-16 h-16 bg-surface rounded flex items-center justify-center">
                <svg class="w-8 h-8 text-muted" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z"/>
                </svg>
              </div>
              
              <div class="flex-1">
                <div class="font-medium text-content">{{ product.name }}</div>
                <div class="text-sm text-muted mt-1">
                  <span class="font-semibold text-primary">¥{{ product.price.toFixed(2) }}</span>
                  <span class="ml-3">库存: {{ product.stock }}</span>
                  <span v-if="product.category" class="ml-3">{{ product.category.name }}</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- 底部操作栏 -->
        <div class="border-t border-divider px-6 py-4 flex justify-between items-center">
          <div class="text-sm text-muted">
            已选择 <span class="font-semibold text-primary">{{ selectedProductIds.length }}</span> 个商品
          </div>
          <div class="flex gap-3">
            <button
              @click="closeAddModal"
              class="px-6 py-2.5 border border-divider text-content rounded-lg hover:bg-surface transition-all duration-200"
            >
              取消
            </button>
            <button
              @click="addSelectedProducts"
              :disabled="selectedProductIds.length === 0 || isAdding"
              :class="[
                'px-6 py-2.5 rounded-lg transition-all duration-200 shadow-md hover:shadow-lg',
                selectedProductIds.length === 0 || isAdding
                  ? 'bg-gray-400 text-gray-200 cursor-not-allowed'
                  : 'bg-primary text-white hover:bg-primary-dark'
              ]"
            >
              {{ isAdding ? '添加中...' : `添加 (${selectedProductIds.length})` }}
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue';
import { apiService } from '../../../services/api';
import Pagination from '../../../components/Pagination.vue';
import { formatDate, debounce } from '../../../utils/adminHelpers';

export default {
  name: 'FeaturedManagement',
  components: {
    Pagination
  },
  emits: ['show-message', 'confirm'],
  setup(props, { emit }) {
    const featuredItems = ref([]);
    const showAddModal = ref(false);
    const showEditModal = ref(false);
    const deletingId = ref(null);
    const editingId = ref(null);
    const pagination = ref({
      currentPage: 1,
      totalPages: 1,
      total: 0,
      perPage: 10
    });

    const featuredForm = ref({
      product: null,
      sort_order: 0,
      is_active: true,
      start_time: '',
      end_time: ''
    });

    // 添加商品相关状态
    const availableProducts = ref([]);
    const selectedProductIds = ref([]);
    const productSearchQuery = ref('');
    const loadingProducts = ref(false);
    const isAdding = ref(false);

    const fetchData = async () => {
      try {
        const params = {
          page: pagination.value.currentPage,
          per_page: pagination.value.perPage
        };
        const data = await apiService.getAllFeatured(params);
        featuredItems.value = data.featured_products || [];
        pagination.value.total = data.total;
        pagination.value.totalPages = data.pages;
      } catch (error) {
        console.error('获取推荐项失败:', error);
        emit('show-message', '获取推荐项失败', 'error');
      }
    };

    const handlePageChange = (page) => {
      pagination.value.currentPage = page;
      fetchData();
    };

    const handlePerPageChange = (perPage) => {
      pagination.value.perPage = perPage;
      pagination.value.currentPage = 1;
      fetchData();
    };

    // 将 ISO 时间转换为 datetime-local 格式
    const convertToDatetimeLocal = (isoString) => {
      if (!isoString) return '';
      try {
        const date = new Date(isoString);
        // 转换为本地时间的 datetime-local 格式
        const year = date.getFullYear();
        const month = String(date.getMonth() + 1).padStart(2, '0');
        const day = String(date.getDate()).padStart(2, '0');
        const hours = String(date.getHours()).padStart(2, '0');
        const minutes = String(date.getMinutes()).padStart(2, '0');
        return `${year}-${month}-${day}T${hours}:${minutes}`;
      } catch (e) {
        return '';
      }
    };

    // 将 datetime-local 格式转换为 ISO 时间
    const convertToISO = (datetimeLocal) => {
      if (!datetimeLocal) return null;
      try {
        return new Date(datetimeLocal).toISOString();
      } catch (e) {
        return null;
      }
    };

    const edit = (item) => {
      editingId.value = item.id;
      featuredForm.value = {
        product: item.product,
        sort_order: item.sort_order || 0,
        is_active: item.is_active !== undefined ? item.is_active : true,
        start_time: convertToDatetimeLocal(item.start_time),
        end_time: convertToDatetimeLocal(item.end_time)
      };
      showEditModal.value = true;
    };

    const saveFeatured = async () => {
      try {
        const updateData = {
          sort_order: featuredForm.value.sort_order,
          is_active: featuredForm.value.is_active,
          start_time: convertToISO(featuredForm.value.start_time),
          end_time: convertToISO(featuredForm.value.end_time)
        };

        await apiService.updateFeatured(editingId.value, updateData);
        emit('show-message', '更新成功', 'success');
        closeModal();
        fetchData();
      } catch (error) {
        console.error('保存失败:', error);
        emit('show-message', '保存失败', 'error');
      }
    };

    const closeModal = () => {
      showEditModal.value = false;
      featuredForm.value = {
        product: null,
        sort_order: 0,
        is_active: true,
        start_time: '',
        end_time: ''
      };
      editingId.value = null;
    };

    const remove = (item) => {
      if (deletingId.value === item.id) return;
      
      emit('confirm', `确定要移除该推荐项吗？`, async () => {
        try {
          deletingId.value = item.id;
          await apiService.deleteFeatured(item.id);
          emit('show-message', '移除成功');
          fetchData();
        } catch (error) {
          console.error('移除失败:', error);
          emit('show-message', '移除失败', 'error');
        } finally {
          deletingId.value = null;
        }
      });
    };

    // 获取可添加的商品列表
    const fetchAvailableProducts = async () => {
      loadingProducts.value = true;
      try {
        const params = {
          page: 1,
          per_page: 100, // 获取更多商品供选择
          search: productSearchQuery.value
        };
        const data = await apiService.getProducts(params);
        
        // 过滤掉已经在推荐列表中的商品
        const featuredProductIds = featuredItems.value.map(item => item.product_id);
        availableProducts.value = (data.products || []).filter(
          product => !featuredProductIds.includes(product.id)
        );
      } catch (error) {
        console.error('获取商品列表失败:', error);
        emit('show-message', '获取商品列表失败', 'error');
      } finally {
        loadingProducts.value = false;
      }
    };

    // 搜索商品（防抖）
    const handleProductSearch = debounce(() => {
      fetchAvailableProducts();
    }, 300);

    // 切换商品选择状态
    const toggleProductSelection = (productId) => {
      const index = selectedProductIds.value.indexOf(productId);
      if (index > -1) {
        selectedProductIds.value.splice(index, 1);
      } else {
        selectedProductIds.value.push(productId);
      }
    };

    // 添加选中的商品到推荐列表
    const addSelectedProducts = async () => {
      if (selectedProductIds.value.length === 0) return;
      
      isAdding.value = true;
      try {
        await apiService.addFeatured({
          product_ids: selectedProductIds.value
        });
        emit('show-message', `成功添加 ${selectedProductIds.value.length} 个推荐项`, 'success');
        closeAddModal();
        fetchData();
      } catch (error) {
        console.error('添加推荐项失败:', error);
        emit('show-message', '添加推荐项失败', 'error');
      } finally {
        isAdding.value = false;
      }
    };

    // 打开添加弹窗
    const openAddModal = () => {
      showAddModal.value = true;
      fetchAvailableProducts();
    };

    // 关闭添加弹窗
    const closeAddModal = () => {
      showAddModal.value = false;
      selectedProductIds.value = [];
      productSearchQuery.value = '';
      availableProducts.value = [];
    };

    onMounted(() => {
      fetchData();
    });

    return {
      featuredItems,
      showAddModal,
      showEditModal,
      deletingId,
      pagination,
      featuredForm,
      availableProducts,
      selectedProductIds,
      productSearchQuery,
      loadingProducts,
      isAdding,
      fetchData,
      handlePageChange,
      handlePerPageChange,
      edit,
      saveFeatured,
      closeModal,
      remove,
      fetchAvailableProducts,
      handleProductSearch,
      toggleProductSelection,
      addSelectedProducts,
      openAddModal,
      closeAddModal,
      formatDate
    };
  }
};
</script>
