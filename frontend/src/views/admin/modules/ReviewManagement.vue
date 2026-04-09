<template>
  <div class="space-y-6">
    <!-- 页面标题 -->
    <div class="flex flex-col sm:flex-row sm:justify-between sm:items-center gap-4">
      <h2 class="text-3xl font-bold text-content">评论管理</h2>
    </div>

    <!-- 筛选区域 -->
    <div class="bg-container rounded-2xl shadow-md p-6">
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <!-- 搜索框 -->
        <div class="lg:col-span-2">
          <label class="block text-sm font-medium text-content mb-2">搜索评论</label>
          <input
            v-model="searchQuery"
            @input="handleSearch"
            type="text"
            placeholder="搜索商品名、用户名、评论内容..."
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
        </div>

        <!-- 评分筛选 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">评分筛选</label>
          <select
            v-model="ratingFilter"
            @change="fetchReviews"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          >
            <option value="">全部评分</option>
            <option value="5">5星</option>
            <option value="4">4星</option>
            <option value="3">3星</option>
            <option value="2">2星</option>
            <option value="1">1星</option>
          </select>
        </div>

        <!-- 排序 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">排序方式</label>
          <select
            v-model="sortBy"
            @change="fetchReviews"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          >
            <option value="created_at_desc">最新优先</option>
            <option value="created_at_asc">最早优先</option>
            <option value="rating_desc">评分从高到低</option>
            <option value="rating_asc">评分从低到高</option>
          </select>
        </div>
      </div>
    </div>

    <!-- 评论列表 -->
    <div class="bg-container rounded-2xl shadow-md overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full">
          <thead class="bg-surface border-b border-divider">
            <tr>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">商品</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">用户</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">评分</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">评论内容</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">评论时间</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">操作</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-divider">
            <tr v-for="review in reviews" :key="review.id" class="hover:bg-surface transition-colors duration-150">
              <td class="px-6 py-4">
                <div class="flex items-center gap-3">
                  <img
                    v-if="review.product?.images?.[0]"
                    :src="review.product.images[0]"
                    :alt="review.product.name"
                    class="w-12 h-12 object-cover rounded-lg"
                  />
                  <div class="min-w-0">
                    <div class="text-sm font-medium text-content truncate max-w-xs">
                      {{ review.product?.name || '未知商品' }}
                    </div>
                    <div class="text-xs text-muted">ID: {{ review.product_id }}</div>
                  </div>
                </div>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <div class="text-sm text-content">{{ review.user?.username || '未知用户' }}</div>
                <div class="text-xs text-muted">{{ review.user?.email || '' }}</div>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <div class="flex items-center gap-1">
                  <svg
                    v-for="star in 5"
                    :key="star"
                    class="w-5 h-5"
                    :class="star <= review.rating ? 'text-yellow-400 fill-current' : 'text-gray-300'"
                    fill="none"
                    stroke="currentColor"
                    viewBox="0 0 24 24"
                  >
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11.049 2.927c.3-.921 1.603-.921 1.902 0l1.519 4.674a1 1 0 00.95.69h4.915c.969 0 1.371 1.24.588 1.81l-3.976 2.888a1 1 0 00-.363 1.118l1.518 4.674c.3.922-.755 1.688-1.538 1.118l-3.976-2.888a1 1 0 00-1.176 0l-3.976 2.888c-.783.57-1.838-.197-1.538-1.118l1.518-4.674a1 1 0 00-.363-1.118l-3.976-2.888c-.784-.57-.38-1.81.588-1.81h4.914a1 1 0 00.951-.69l1.519-4.674z"/>
                  </svg>
                </div>
                <div class="text-xs text-muted mt-1">{{ review.rating }}.0 分</div>
              </td>
              <td class="px-6 py-4">
                <div class="text-sm text-content max-w-md">
                  <p class="line-clamp-2">{{ review.comment || '用户未留下评论内容' }}</p>
                </div>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <div class="text-sm text-content">{{ formatDate(review.created_at) }}</div>
              </td>
              <td class="px-6 py-4 whitespace-nowrap text-sm">
                <div class="flex items-center gap-2">
                  <button
                    @click="viewReviewDetail(review)"
                    class="text-primary hover:text-primary-dark transition-colors duration-150"
                    title="查看详情"
                  >
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/>
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"/>
                    </svg>
                  </button>
                  <button
                    @click="confirmDeleteReview(review)"
                    class="text-error hover:text-error-dark transition-colors duration-150"
                    title="删除"
                  >
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"/>
                    </svg>
                  </button>
                </div>
              </td>
            </tr>
            <tr v-if="reviews.length === 0">
              <td colspan="6" class="px-6 py-12 text-center text-muted">
                <svg class="w-16 h-16 mx-auto mb-4 text-muted opacity-50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 8h10M7 12h4m1 8l-4-4H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-3l-4 4z"/>
                </svg>
                <p class="text-lg">暂无评论数据</p>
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

    <!-- 评论详情模态框 -->
    <div v-if="showDetailModal" class="fixed inset-0 bg-black bg-opacity-50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="bg-container rounded-2xl shadow-2xl max-w-2xl w-full max-h-[90vh] overflow-y-auto">
        <div class="sticky top-0 bg-container border-b border-divider px-6 py-4 flex justify-between items-center">
          <h3 class="text-2xl font-bold text-content">评论详情</h3>
          <button @click="showDetailModal = false" class="text-muted hover:text-content transition-colors">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <div v-if="selectedReview" class="p-6 space-y-6">
          <!-- 商品信息 -->
          <div class="flex items-center gap-4 p-4 bg-surface rounded-xl">
            <img
              v-if="selectedReview.product?.images?.[0]"
              :src="selectedReview.product.images[0]"
              :alt="selectedReview.product.name"
              class="w-20 h-20 object-cover rounded-lg"
            />
            <div>
              <h4 class="font-semibold text-content text-lg">{{ selectedReview.product?.name }}</h4>
              <p class="text-sm text-muted">商品ID: {{ selectedReview.product_id }}</p>
            </div>
          </div>

          <!-- 用户信息 -->
          <div class="grid grid-cols-2 gap-4">
            <div>
              <span class="text-sm text-muted">评论用户：</span>
              <span class="text-sm text-content font-medium">{{ selectedReview.user?.username || '未知用户' }}</span>
            </div>
            <div>
              <span class="text-sm text-muted">用户邮箱：</span>
              <span class="text-sm text-content">{{ selectedReview.user?.email || '未提供' }}</span>
            </div>
          </div>

          <!-- 评分 -->
          <div>
            <span class="text-sm text-muted block mb-2">评分：</span>
            <div class="flex items-center gap-2">
              <div class="flex items-center gap-1">
                <svg
                  v-for="star in 5"
                  :key="star"
                  class="w-6 h-6"
                  :class="star <= selectedReview.rating ? 'text-yellow-400 fill-current' : 'text-gray-300'"
                  fill="none"
                  stroke="currentColor"
                  viewBox="0 0 24 24"
                >
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11.049 2.927c.3-.921 1.603-.921 1.902 0l1.519 4.674a1 1 0 00.95.69h4.915c.969 0 1.371 1.24.588 1.81l-3.976 2.888a1 1 0 00-.363 1.118l1.518 4.674c.3.922-.755 1.688-1.538 1.118l-3.976-2.888a1 1 0 00-1.176 0l-3.976 2.888c-.783.57-1.838-.197-1.538-1.118l1.518-4.674a1 1 0 00-.363-1.118l-3.976-2.888c-.784-.57-.38-1.81.588-1.81h4.914a1 1 0 00.951-.69l1.519-4.674z"/>
                </svg>
              </div>
              <span class="text-lg font-semibold text-content">{{ selectedReview.rating }}.0 分</span>
            </div>
          </div>

          <!-- 评论内容 -->
          <div>
            <span class="text-sm text-muted block mb-2">评论内容：</span>
            <div class="p-4 bg-surface rounded-xl text-content whitespace-pre-wrap">
              {{ selectedReview.comment || '用户未留下评论内容' }}
            </div>
          </div>

          <!-- 评论时间 -->
          <div>
            <span class="text-sm text-muted">评论时间：</span>
            <span class="text-sm text-content">{{ formatDate(selectedReview.created_at) }}</span>
          </div>
        </div>

        <div class="border-t border-divider px-6 py-4 flex justify-end">
          <button
            @click="showDetailModal = false"
            class="px-6 py-2.5 bg-primary text-white rounded-lg hover:bg-primary-dark transition-all duration-200"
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
import { formatDate, debounce } from '../../../utils/adminHelpers';
import Pagination from '../../../components/Pagination.vue';

export default {
  name: 'ReviewManagement',
  components: { Pagination },
  emits: ['show-message', 'confirm'],
  setup(props, { emit }) {
    const reviews = ref([]);
    const searchQuery = ref('');
    const ratingFilter = ref('');
    const sortBy = ref('created_at_desc');
    const pagination = ref({
      currentPage: 1,
      totalPages: 1,
      total: 0,
      perPage: 10
    });

    const showDetailModal = ref(false);
    const selectedReview = ref(null);

    // 获取评论列表
    const fetchReviews = async () => {
      try {
        const params = {
          page: pagination.value.currentPage,
          per_page: pagination.value.perPage,
          search: searchQuery.value,
          rating: ratingFilter.value,
          sort_by: sortBy.value
        };

        const data = await apiService.getReviews(params);
        reviews.value = data.reviews || [];
        pagination.value = {
          currentPage: data.page || 1,
          totalPages: data.pages || 1,
          total: data.total || 0,
          perPage: data.per_page || 10
        };
      } catch (error) {
        console.error('获取评论失败:', error);
        emit('show-message', '获取评论失败', 'error');
      }
    };

    // 搜索防抖
    const handleSearch = debounce(() => {
      pagination.value.currentPage = 1;
      fetchReviews();
    }, 500);

    // 分页处理
    const handlePageChange = (page) => {
      pagination.value.currentPage = page;
      fetchReviews();
    };

    const handlePerPageChange = (perPage) => {
      pagination.value.perPage = perPage;
      pagination.value.currentPage = 1;
      fetchReviews();
    };

    // 查看评论详情
    const viewReviewDetail = (review) => {
      selectedReview.value = review;
      showDetailModal.value = true;
    };

    // 确认删除评论
    const confirmDeleteReview = (review) => {
      emit('confirm', {
        message: `确定要删除该评论吗？此操作不可恢复。`,
        onConfirm: () => deleteReview(review.id)
      });
    };

    // 删除评论
    const deleteReview = async (id) => {
      try {
        await apiService.deleteReview(id);
        emit('show-message', '评论删除成功', 'success');
        fetchReviews();
      } catch (error) {
        console.error('删除评论失败:', error);
        emit('show-message', '删除评论失败', 'error');
      }
    };

    onMounted(() => {
      fetchReviews();
    });

    return {
      reviews,
      searchQuery,
      ratingFilter,
      sortBy,
      pagination,
      showDetailModal,
      selectedReview,
      fetchReviews,
      handleSearch,
      handlePageChange,
      handlePerPageChange,
      viewReviewDetail,
      confirmDeleteReview,
      deleteReview,
      formatDate
    };
  }
};
</script>

<style scoped>
.line-clamp-2 {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style>
