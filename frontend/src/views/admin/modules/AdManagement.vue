<template>
  <div class="space-y-6">
    <!-- 页面标题 -->
    <div class="flex flex-col sm:flex-row sm:justify-between sm:items-center gap-4">
      <h2 class="text-3xl font-bold text-content">广告管理</h2>
      <button
        @click="showAddModal = true"
        class="inline-flex items-center gap-2 px-6 py-3 bg-primary text-white rounded-xl hover:bg-primary-dark transition-all duration-200 shadow-lg hover:shadow-xl"
      >
        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/>
        </svg>
        新增广告
      </button>
    </div>

    <!-- 广告列表 -->
    <div class="bg-container rounded-2xl shadow-md overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full">
          <thead class="bg-surface border-b border-divider">
            <tr>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">排序</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">预览</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">标题</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">链接</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">状态</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">创建时间</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">操作</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-divider">
            <tr v-for="ad in ads" :key="ad.id" class="hover:bg-surface transition-colors duration-150">
              <td class="px-6 py-4 whitespace-nowrap">
                <span class="text-sm font-semibold text-primary">{{ ad.sort_order }}</span>
              </td>
              <td class="px-6 py-4">
                <img
                  v-if="ad.image_url"
                  :src="ad.image_url"
                  :alt="ad.title"
                  class="w-32 h-20 object-cover rounded-lg shadow-sm"
                />
                <div v-else class="w-32 h-20 bg-surface rounded-lg flex items-center justify-center">
                  <svg class="w-8 h-8 text-muted" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z"/>
                  </svg>
                </div>
              </td>
              <td class="px-6 py-4">
                <div class="text-sm font-medium text-content">{{ ad.title }}</div>
                <div v-if="ad.description" class="text-xs text-muted mt-1 max-w-xs truncate">{{ ad.description }}</div>
              </td>
              <td class="px-6 py-4">
                <a
                  v-if="ad.link_url"
                  :href="ad.link_url"
                  target="_blank"
                  class="text-sm text-primary hover:underline max-w-xs truncate block"
                >
                  {{ ad.link_url }}
                </a>
                <span v-else class="text-sm text-muted">无链接</span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <span :class="['px-3 py-1 text-xs font-medium rounded-full', ad.is_active ? 'bg-surface-success text-highlight-success' : 'bg-surface-neutral text-muted']">
                  {{ ad.is_active ? '已启用' : '已禁用' }}
                </span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <div class="text-sm text-content">{{ formatDate(ad.created_at) }}</div>
              </td>
              <td class="px-6 py-4 whitespace-nowrap text-sm">
                <div class="flex items-center gap-2">
                  <button
                    @click="toggleAdStatus(ad)"
                    :class="['transition-colors duration-150', ad.is_active ? 'text-warning hover:text-warning-dark' : 'text-success hover:text-success-dark']"
                    :title="ad.is_active ? '禁用' : '启用'"
                  >
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path v-if="ad.is_active" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M18.364 18.364A9 9 0 005.636 5.636m12.728 12.728A9 9 0 015.636 5.636m12.728 12.728L5.636 5.636"/>
                      <path v-else stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/>
                    </svg>
                  </button>
                  <button
                    @click="editAd(ad)"
                    class="text-primary hover:text-primary-dark transition-colors duration-150"
                    title="编辑"
                  >
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"/>
                    </svg>
                  </button>
                  <button
                    @click="confirmDeleteAd(ad)"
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
            <tr v-if="ads.length === 0">
              <td colspan="7" class="px-6 py-12 text-center text-muted">
                <svg class="w-16 h-16 mx-auto mb-4 text-muted opacity-50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z"/>
                </svg>
                <p class="text-lg">暂无广告数据</p>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- 新增/编辑广告模态框 -->
    <div v-if="showAddModal || showEditModal" class="fixed inset-0 bg-black bg-opacity-50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="bg-container rounded-2xl shadow-2xl max-w-2xl w-full max-h-[90vh] overflow-y-auto">
        <div class="sticky top-0 bg-container border-b border-divider px-6 py-4 flex justify-between items-center">
          <h3 class="text-2xl font-bold text-content">{{ showEditModal ? '编辑广告' : '新增广告' }}</h3>
          <button @click="closeModal" class="text-muted hover:text-content transition-colors">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <div class="p-6 space-y-6">
          <!-- 标题 -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">广告标题 *</label>
            <input
              v-model="adForm.title"
              type="text"
              placeholder="请输入广告标题"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
            />
          </div>

          <!-- 描述 -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">广告描述</label>
            <textarea
              v-model="adForm.description"
              rows="3"
              placeholder="请输入广告描述"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200 resize-none"
            ></textarea>
          </div>

          <!-- 图片URL -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">图片URL *</label>
            <input
              v-model="adForm.image_url"
              type="text"
              placeholder="请输入图片URL"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
            />
            <div v-if="adForm.image_url" class="mt-3">
              <img :src="adForm.image_url" alt="预览" class="w-full h-40 object-cover rounded-lg" />
            </div>
          </div>

          <!-- 链接URL -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">跳转链接</label>
            <input
              v-model="adForm.link_url"
              type="text"
              placeholder="请输入跳转链接"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
            />
          </div>

          <!-- 排序和状态 -->
          <div class="grid grid-cols-2 gap-4">
            <div>
              <label class="block text-sm font-medium text-content mb-2">排序</label>
              <input
                v-model.number="adForm.sort_order"
                type="number"
                min="0"
                placeholder="数值越小越靠前"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
              />
            </div>
            <div>
              <label class="block text-sm font-medium text-content mb-2">状态</label>
              <select
                v-model="adForm.is_active"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
              >
                <option :value="true">启用</option>
                <option :value="false">禁用</option>
              </select>
            </div>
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
            @click="saveAd"
            class="px-6 py-2.5 bg-primary text-white rounded-lg hover:bg-primary-dark transition-all duration-200 shadow-md hover:shadow-lg"
          >
            保存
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

export default {
  name: 'AdManagement',
  emits: ['show-message', 'confirm'],
  setup(props, { emit }) {
    const ads = ref([]);
    const showAddModal = ref(false);
    const showEditModal = ref(false);
    const adForm = ref({
      title: '',
      description: '',
      image_url: '',
      link_url: '',
      sort_order: 0,
      is_active: true
    });
    const editingId = ref(null);

    // 获取广告列表
    const fetchAds = async () => {
      try {
        const data = await apiService.getAllAds();
        ads.value = data.ads || [];
      } catch (error) {
        console.error('获取广告列表失败:', error);
        emit('show-message', '获取广告列表失败', 'error');
      }
    };

    // 编辑广告
    const editAd = (ad) => {
      editingId.value = ad.id;
      adForm.value = {
        title: ad.title,
        description: ad.description || '',
        image_url: ad.image_url,
        link_url: ad.link_url || '',
        sort_order: ad.sort_order || 0,
        is_active: ad.is_active
      };
      showEditModal.value = true;
    };

    // 保存广告
    const saveAd = async () => {
      if (!adForm.value.title.trim()) {
        emit('show-message', '请输入广告标题', 'error');
        return;
      }
      if (!adForm.value.image_url.trim()) {
        emit('show-message', '请输入图片URL', 'error');
        return;
      }

      try {
        if (showEditModal.value) {
          await apiService.updateAd(editingId.value, adForm.value);
          emit('show-message', '广告更新成功', 'success');
        } else {
          await apiService.createAd(adForm.value);
          emit('show-message', '广告创建成功', 'success');
        }
        closeModal();
        fetchAds();
      } catch (error) {
        console.error('保存广告失败:', error);
        emit('show-message', '保存广告失败', 'error');
      }
    };

    // 切换广告状态
    const toggleAdStatus = async (ad) => {
      try {
        await apiService.updateAd(ad.id, { is_active: !ad.is_active });
        emit('show-message', `广告已${ad.is_active ? '禁用' : '启用'}`, 'success');
        fetchAds();
      } catch (error) {
        console.error('更新广告状态失败:', error);
        emit('show-message', '更新广告状态失败', 'error');
      }
    };

    // 确认删除广告
    const confirmDeleteAd = (ad) => {
      emit('confirm', {
        message: `确定要删除广告"${ad.title}"吗？`,
        onConfirm: () => deleteAd(ad.id)
      });
    };

    // 删除广告
    const deleteAd = async (id) => {
      try {
        await apiService.deleteAd(id);
        emit('show-message', '广告删除成功', 'success');
        fetchAds();
      } catch (error) {
        console.error('删除广告失败:', error);
        emit('show-message', '删除广告失败', 'error');
      }
    };

    // 关闭模态框
    const closeModal = () => {
      showAddModal.value = false;
      showEditModal.value = false;
      adForm.value = {
        title: '',
        description: '',
        image_url: '',
        link_url: '',
        sort_order: 0,
        is_active: true
      };
      editingId.value = null;
    };

    onMounted(() => {
      fetchAds();
    });

    return {
      ads,
      showAddModal,
      showEditModal,
      adForm,
      fetchAds,
      editAd,
      saveAd,
      toggleAdStatus,
      confirmDeleteAd,
      deleteAd,
      closeModal,
      formatDate
    };
  }
};
</script>
