<template>
  <div class="space-y-6">
    <!-- 页面标题 -->
    <div class="flex flex-col sm:flex-row sm:justify-between sm:items-center gap-4">
      <h2 class="text-3xl font-bold text-content">分类管理</h2>
      <button
        @click="showAddModal = true"
        class="inline-flex items-center gap-2 px-6 py-3 bg-primary text-white rounded-xl hover:bg-primary-dark transition-all duration-200 shadow-lg hover:shadow-xl"
      >
        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/>
        </svg>
        新增分类
      </button>
    </div>

    <!-- 分类列表 -->
    <div class="bg-container rounded-2xl shadow-md overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full">
          <thead class="bg-surface border-b border-divider">
            <tr>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">ID</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">分类名称</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">描述</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">排序</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">商品数量</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">创建时间</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">操作</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-divider">
            <tr v-for="category in categories" :key="category.id" class="hover:bg-surface transition-colors duration-150">
              <td class="px-6 py-4 whitespace-nowrap">
                <span class="text-sm font-mono text-muted">{{ category.id }}</span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <div class="font-medium text-content">{{ category.name }}</div>
              </td>
              <td class="px-6 py-4">
                <div class="text-sm text-muted max-w-xs truncate">{{ category.description || '暂无描述' }}</div>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <span class="text-sm text-content">{{ category.sort_order || 0 }}</span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <span class="px-3 py-1 text-xs font-medium bg-surface-info text-highlight-info rounded-full">
                  {{ category.product_count || 0 }} 个商品
                </span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <div class="text-sm text-content">{{ formatDate(category.created_at) }}</div>
              </td>
              <td class="px-6 py-4 whitespace-nowrap text-sm">
                <div class="flex items-center gap-2">
                  <button
                    @click="editCategory(category)"
                    class="text-primary hover:text-primary-dark transition-colors duration-150"
                    title="编辑"
                  >
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"/>
                    </svg>
                  </button>
                  <button
                    @click="confirmDeleteCategory(category)"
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
            <tr v-if="categories.length === 0">
              <td colspan="7" class="px-6 py-12 text-center text-muted">
                <svg class="w-16 h-16 mx-auto mb-4 text-muted opacity-50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 7h.01M7 3h5c.512 0 1.024.195 1.414.586l7 7a2 2 0 010 2.828l-7 7a2 2 0 01-2.828 0l-7-7A1.994 1.994 0 013 12V7a4 4 0 014-4z"/>
                </svg>
                <p class="text-lg">暂无分类数据</p>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- 新增/编辑分类模态框 -->
    <div v-if="showAddModal || showEditModal" class="fixed inset-0 bg-black bg-opacity-50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="bg-container rounded-2xl shadow-2xl max-w-2xl w-full">
        <div class="border-b border-divider px-6 py-4 flex justify-between items-center">
          <h3 class="text-2xl font-bold text-content">{{ showEditModal ? '编辑分类' : '新增分类' }}</h3>
          <button @click="closeModal" class="text-muted hover:text-content transition-colors">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <div class="p-6 space-y-6">
          <!-- 分类名称 -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">分类名称 *</label>
            <input
              v-model="categoryForm.name"
              type="text"
              placeholder="请输入分类名称"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
            />
          </div>

          <!-- 分类描述 -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">分类描述</label>
            <textarea
              v-model="categoryForm.description"
              rows="3"
              placeholder="请输入分类描述"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200 resize-none"
            ></textarea>
          </div>

          <!-- 排序 -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">排序</label>
            <input
              v-model.number="categoryForm.sort_order"
              type="number"
              min="0"
              placeholder="数值越小越靠前"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
            />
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
            @click="saveCategory"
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
  name: 'CategoryManagement',
  emits: ['show-message', 'confirm'],
  setup(props, { emit }) {
    const categories = ref([]);
    const showAddModal = ref(false);
    const showEditModal = ref(false);
    const categoryForm = ref({
      name: '',
      description: '',
      sort_order: 0
    });
    const editingId = ref(null);

    // 获取分类列表
    const fetchCategories = async () => {
      try {
        const data = await apiService.getCategories();
        categories.value = data.categories || [];
      } catch (error) {
        console.error('获取分类列表失败:', error);
        emit('show-message', '获取分类列表失败', 'error');
      }
    };

    // 编辑分类
    const editCategory = (category) => {
      editingId.value = category.id;
      categoryForm.value = {
        name: category.name,
        description: category.description || '',
        sort_order: category.sort_order || 0
      };
      showEditModal.value = true;
    };

    // 保存分类
    const saveCategory = async () => {
      if (!categoryForm.value.name.trim()) {
        emit('show-message', '请输入分类名称', 'error');
        return;
      }

      try {
        if (showEditModal.value) {
          await apiService.updateCategory(editingId.value, categoryForm.value);
          emit('show-message', '分类更新成功', 'success');
        } else {
          await apiService.createCategory(categoryForm.value);
          emit('show-message', '分类创建成功', 'success');
        }
        closeModal();
        fetchCategories();
      } catch (error) {
        console.error('保存分类失败:', error);
        emit('show-message', '保存分类失败', 'error');
      }
    };

    // 确认删除分类
    const confirmDeleteCategory = (category) => {
      if (category.product_count > 0) {
        emit('show-message', '该分类下还有商品，无法删除', 'error');
        return;
      }

      emit('confirm', {
        message: `确定要删除分类"${category.name}"吗？`,
        onConfirm: () => deleteCategory(category.id)
      });
    };

    // 删除分类
    const deleteCategory = async (id) => {
      try {
        await apiService.deleteCategory(id);
        emit('show-message', '分类删除成功', 'success');
        fetchCategories();
      } catch (error) {
        console.error('删除分类失败:', error);
        emit('show-message', '删除分类失败', 'error');
      }
    };

    // 关闭模态框
    const closeModal = () => {
      showAddModal.value = false;
      showEditModal.value = false;
      categoryForm.value = {
        name: '',
        description: '',
        sort_order: 0
      };
      editingId.value = null;
    };

    onMounted(() => {
      fetchCategories();
    });

    return {
      categories,
      showAddModal,
      showEditModal,
      categoryForm,
      fetchCategories,
      editCategory,
      saveCategory,
      confirmDeleteCategory,
      deleteCategory,
      closeModal,
      formatDate
    };
  }
};
</script>
