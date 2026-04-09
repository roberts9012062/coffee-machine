<template>
  <div class="space-y-6">
    <!-- 页面标题 -->
    <div class="flex flex-col sm:flex-row sm:justify-between sm:items-center gap-4">
      <h2 class="text-3xl font-bold text-content">快捷链接管理</h2>
      <button
        @click="showAddModal = true"
        class="inline-flex items-center gap-2 px-6 py-3 bg-primary text-white rounded-xl hover:bg-primary-dark transition-all duration-200 shadow-lg hover:shadow-xl"
      >
        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/>
        </svg>
        新增快捷链接
      </button>
    </div>

    <!-- 搜索栏 -->
    <div class="bg-container rounded-xl shadow-md p-4">
      <div class="flex flex-col sm:flex-row gap-4">
        <div class="flex-1">
          <input
            v-model="searchQuery"
            @input="handleSearch"
            type="text"
            placeholder="搜索标题或链接..."
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
        </div>
      </div>
    </div>

    <!-- 快捷链接列表 -->
    <div class="bg-container rounded-2xl shadow-md overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full">
          <thead class="bg-surface border-b border-divider">
            <tr>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">排序</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">标题</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">链接</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">图标</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">点击次数</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">需登录</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">状态</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">操作</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-divider">
            <tr v-for="link in quickLinks" :key="link.id" class="hover:bg-surface transition-colors duration-150">
              <td class="px-6 py-4 whitespace-nowrap">
                <span class="text-sm font-semibold text-primary">{{ link.sort_order }}</span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <div class="font-medium text-content">{{ link.title }}</div>
              </td>
              <td class="px-6 py-4">
                <div class="text-sm text-content max-w-xs truncate">{{ link.url }}</div>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <div v-if="link.icon" class="flex items-center gap-2">
                  <span class="text-xs text-muted">{{ link.icon.substring(0, 20) }}...</span>
                </div>
                <span v-else class="text-xs text-muted">无图标</span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <span class="text-sm text-content">{{ link.click_count || 0 }}</span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <span :class="['px-3 py-1 text-xs font-medium rounded-full', link.requires_auth ? 'bg-surface-warning text-highlight-warning' : 'bg-surface-success text-highlight-success']">
                  {{ link.requires_auth ? '是' : '否' }}
                </span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <span :class="['px-3 py-1 text-xs font-medium rounded-full', link.is_active ? 'bg-surface-success text-highlight-success' : 'bg-surface-neutral text-muted']">
                  {{ link.is_active ? '已启用' : '已禁用' }}
                </span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap text-sm">
                <div class="flex items-center gap-2">
                  <button
                    @click="toggleLinkStatus(link)"
                    :class="['transition-colors duration-150', link.is_active ? 'text-warning hover:text-warning-dark' : 'text-success hover:text-success-dark']"
                    :title="link.is_active ? '禁用' : '启用'"
                  >
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path v-if="link.is_active" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M18.364 18.364A9 9 0 005.636 5.636m12.728 12.728A9 9 0 015.636 5.636m12.728 12.728L5.636 5.636"/>
                      <path v-else stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/>
                    </svg>
                  </button>
                  <button
                    @click="editLink(link)"
                    class="text-primary hover:text-primary-dark transition-colors duration-150"
                    title="编辑"
                  >
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"/>
                    </svg>
                  </button>
                  <button
                    @click="confirmDeleteLink(link)"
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
            <tr v-if="quickLinks.length === 0">
              <td colspan="8" class="px-6 py-12 text-center text-muted">
                <svg class="w-16 h-16 mx-auto mb-4 text-muted opacity-50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13.828 10.172a4 4 0 00-5.656 0l-4 4a4 4 0 105.656 5.656l1.102-1.101m-.758-4.899a4 4 0 005.656 0l4-4a4 4 0 00-5.656-5.656l-1.1 1.1"/>
                </svg>
                <p class="text-lg">暂无快捷链接数据</p>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- 分页 -->
      <div v-if="totalPages > 1" class="border-t border-divider px-6 py-4">
        <div class="flex flex-col sm:flex-row justify-between items-center gap-4">
          <div class="text-sm text-muted">
            共 {{ total }} 条记录，第 {{ currentPage }} / {{ totalPages }} 页
          </div>
          <div class="flex gap-2">
            <button
              @click="goToPage(currentPage - 1)"
              :disabled="currentPage === 1"
              :class="['px-4 py-2 rounded-lg transition-all duration-200', currentPage === 1 ? 'bg-surface text-muted cursor-not-allowed' : 'bg-primary text-white hover:bg-primary-dark']"
            >
              上一页
            </button>
            <button
              @click="goToPage(currentPage + 1)"
              :disabled="currentPage === totalPages"
              :class="['px-4 py-2 rounded-lg transition-all duration-200', currentPage === totalPages ? 'bg-surface text-muted cursor-not-allowed' : 'bg-primary text-white hover:bg-primary-dark']"
            >
              下一页
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- 新增/编辑链接模态框 -->
    <div v-if="showAddModal || showEditModal" class="fixed inset-0 bg-black bg-opacity-50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="bg-container rounded-2xl shadow-2xl max-w-2xl w-full max-h-[90vh] overflow-y-auto">
        <div class="border-b border-divider px-6 py-4 flex justify-between items-center sticky top-0 bg-container z-10">
          <h3 class="text-2xl font-bold text-content">{{ showEditModal ? '编辑快捷链接' : '新增快捷链接' }}</h3>
          <button @click="closeModal" class="text-muted hover:text-content transition-colors">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <div class="p-6 space-y-6">
          <!-- 标题 -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">链接标题 *</label>
            <input
              v-model="linkForm.title"
              type="text"
              placeholder="请输入链接标题"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
            />
          </div>

          <!-- URL -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">链接地址 *</label>
            <div class="flex gap-2">
              <input
                v-model="linkForm.url"
                type="text"
                placeholder="请输入链接地址（如：/products 或 https://example.com）"
                class="flex-1 px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
              />
              <button
                @click="openPageSelector"
                type="button"
                class="px-4 py-2.5 bg-surface border border-divider text-content rounded-lg hover:bg-primary hover:text-white transition-all duration-200 flex items-center gap-2 whitespace-nowrap"
                title="从自定义页面选择"
              >
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 21h10a2 2 0 002-2V9.414a1 1 0 00-.293-.707l-5.414-5.414A1 1 0 0012.586 3H7a2 2 0 00-2 2v14a2 2 0 002 2z"/>
                </svg>
                选择页面
              </button>
            </div>
          </div>

          <!-- 图标 -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">图标路径</label>
            <textarea
              v-model="linkForm.icon"
              rows="3"
              placeholder="SVG path 数据（可选）"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
            ></textarea>
            <p class="mt-1 text-xs text-muted">示例：M13.828 10.172a4 4 0 00-5.656 0l-4 4...</p>
          </div>

          <!-- 排序、需登录、状态 -->
          <div class="grid grid-cols-3 gap-4">
            <div>
              <label class="block text-sm font-medium text-content mb-2">排序</label>
              <input
                v-model.number="linkForm.sort_order"
                type="number"
                min="0"
                placeholder="数值越小越靠前"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
              />
            </div>
            <div>
              <label class="block text-sm font-medium text-content mb-2">需要登录</label>
              <select
                v-model="linkForm.requires_auth"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
              >
                <option :value="false">否</option>
                <option :value="true">是</option>
              </select>
            </div>
            <div>
              <label class="block text-sm font-medium text-content mb-2">状态</label>
              <select
                v-model="linkForm.is_active"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
              >
                <option :value="true">启用</option>
                <option :value="false">禁用</option>
              </select>
            </div>
          </div>
        </div>

        <div class="border-t border-divider px-6 py-4 flex justify-end gap-3 sticky bottom-0 bg-container">
          <button
            @click="closeModal"
            class="px-6 py-2.5 border border-divider text-content rounded-lg hover:bg-surface transition-all duration-200"
          >
            取消
          </button>
          <button
            @click="saveLink"
            class="px-6 py-2.5 bg-primary text-white rounded-lg hover:bg-primary-dark transition-all duration-200 shadow-md hover:shadow-lg"
          >
            保存
          </button>
        </div>
      </div>
    </div>

    <!-- 页面选择器模态框 -->
    <div v-if="showPageSelector" class="fixed inset-0 bg-black bg-opacity-50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="bg-container rounded-2xl shadow-2xl max-w-3xl w-full max-h-[80vh] flex flex-col">
        <div class="border-b border-divider px-6 py-4 flex justify-between items-center">
          <h3 class="text-2xl font-bold text-content">选择自定义页面</h3>
          <button @click="closePageSelector" class="text-muted hover:text-content transition-colors">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <!-- 搜索框 -->
        <div class="px-6 py-4 border-b border-divider">
          <div class="relative">
            <input
              v-model="pageSearch"
              @input="searchPages"
              type="text"
              placeholder="搜索页面标题或别名..."
              class="w-full px-4 py-2.5 pl-10 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
            />
            <svg class="w-5 h-5 absolute left-3 top-1/2 -translate-y-1/2 text-muted" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/>
            </svg>
          </div>
        </div>

        <!-- 页面列表 -->
        <div class="flex-1 overflow-y-auto p-6">
          <div v-if="loadingPages" class="flex items-center justify-center py-12">
            <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
          </div>
          
          <div v-else-if="customPages.length === 0" class="text-center py-12 text-muted">
            <svg class="w-16 h-16 mx-auto mb-4 opacity-50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/>
            </svg>
            <p class="text-lg">暂无自定义页面</p>
          </div>

          <div v-else class="space-y-2">
            <button
              v-for="page in customPages"
              :key="page.id"
              @click="selectPage(page)"
              class="w-full text-left px-4 py-3 bg-surface hover:bg-primary hover:text-white border border-divider rounded-lg transition-all duration-200 group"
            >
              <div class="flex items-start justify-between">
                <div class="flex-1">
                  <div class="font-medium text-content group-hover:text-white">{{ page.title }}</div>
                  <div class="text-sm text-muted group-hover:text-white/80 mt-1">
                    <span class="font-mono">/pages/{{ page.slug }}</span>
                  </div>
                </div>
                <div class="flex items-center gap-2 ml-4">
                  <span v-if="page.is_active" class="px-2 py-1 text-xs bg-surface-success text-highlight-success rounded-full group-hover:bg-white group-hover:text-success">
                    启用
                  </span>
                  <span v-else class="px-2 py-1 text-xs bg-surface-neutral text-muted rounded-full group-hover:bg-white group-hover:text-gray-600">
                    禁用
                  </span>
                  <svg class="w-5 h-5 text-muted group-hover:text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/>
                  </svg>
                </div>
              </div>
            </button>
          </div>
        </div>

        <!-- 底部 -->
        <div class="border-t border-divider px-6 py-4 flex justify-end">
          <button
            @click="closePageSelector"
            class="px-6 py-2.5 border border-divider text-content rounded-lg hover:bg-surface transition-all duration-200"
          >
            取消
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue';
import { apiService } from '../../../services/api';

export default {
  name: 'QuickLinkManagement',
  emits: ['show-message', 'confirm'],
  setup(props, { emit }) {
    const quickLinks = ref([]);
    const showAddModal = ref(false);
    const showEditModal = ref(false);
    const searchQuery = ref('');
    const currentPage = ref(1);
    const totalPages = ref(1);
    const total = ref(0);
    const perPage = ref(10);
    
    const linkForm = ref({
      title: '',
      url: '',
      icon: '',
      sort_order: 0,
      requires_auth: false,
      is_active: true
    });
    const editingId = ref(null);

    // 页面选择器相关状态
    const showPageSelector = ref(false);
    const customPages = ref([]);
    const pageSearch = ref('');
    const loadingPages = ref(false);
    let searchTimeout = null;

    // 获取快捷链接列表
    const fetchQuickLinks = async () => {
      try {
        const response = await fetch(`http://localhost:5000/api/quick-links/admin?page=${currentPage.value}&per_page=${perPage.value}&search=${searchQuery.value}`, {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('access_token')}`
          }
        });
        const data = await response.json();
        quickLinks.value = data.quick_links || [];
        total.value = data.total || 0;
        totalPages.value = data.pages || 1;
        currentPage.value = data.current_page || 1;
      } catch (error) {
        console.error('获取快捷链接列表失败:', error);
        emit('show-message', '获取快捷链接列表失败', 'error');
      }
    };

    // 搜索
    const handleSearch = () => {
      currentPage.value = 1;
      fetchQuickLinks();
    };

    // 分页
    const goToPage = (page) => {
      if (page >= 1 && page <= totalPages.value) {
        currentPage.value = page;
        fetchQuickLinks();
      }
    };

    // 编辑链接
    const editLink = (link) => {
      editingId.value = link.id;
      linkForm.value = {
        title: link.title,
        url: link.url,
        icon: link.icon || '',
        sort_order: link.sort_order || 0,
        requires_auth: link.requires_auth || false,
        is_active: link.is_active
      };
      showEditModal.value = true;
    };

    // 保存链接
    const saveLink = async () => {
      if (!linkForm.value.title.trim()) {
        emit('show-message', '请输入链接标题', 'error');
        return;
      }
      if (!linkForm.value.url.trim()) {
        emit('show-message', '请输入链接地址', 'error');
        return;
      }

      try {
        const url = showEditModal.value 
          ? `http://localhost:5000/api/quick-links/${editingId.value}`
          : 'http://localhost:5000/api/quick-links/';
        
        const response = await fetch(url, {
          method: showEditModal.value ? 'PUT' : 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${localStorage.getItem('access_token')}`
          },
          body: JSON.stringify(linkForm.value)
        });

        if (response.ok) {
          emit('show-message', showEditModal.value ? '快捷链接更新成功' : '快捷链接创建成功', 'success');
          closeModal();
          fetchQuickLinks();
        } else {
          const data = await response.json();
          emit('show-message', data.message || '保存失败', 'error');
        }
      } catch (error) {
        console.error('保存快捷链接失败:', error);
        emit('show-message', '保存快捷链接失败', 'error');
      }
    };

    // 切换链接状态
    const toggleLinkStatus = async (link) => {
      try {
        const response = await fetch(`http://localhost:5000/api/quick-links/${link.id}`, {
          method: 'PUT',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${localStorage.getItem('access_token')}`
          },
          body: JSON.stringify({ is_active: !link.is_active })
        });

        if (response.ok) {
          emit('show-message', `快捷链接已${link.is_active ? '禁用' : '启用'}`, 'success');
          fetchQuickLinks();
        } else {
          emit('show-message', '更新状态失败', 'error');
        }
      } catch (error) {
        console.error('更新快捷链接状态失败:', error);
        emit('show-message', '更新快捷链接状态失败', 'error');
      }
    };

    // 确认删除链接
    const confirmDeleteLink = (link) => {
      emit('confirm', {
        message: `确定要删除快捷链接"${link.title}"吗？`,
        onConfirm: () => deleteLink(link.id)
      });
    };

    // 删除链接
    const deleteLink = async (id) => {
      try {
        const response = await fetch(`http://localhost:5000/api/quick-links/${id}`, {
          method: 'DELETE',
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('access_token')}`
          }
        });

        if (response.ok) {
          emit('show-message', '快捷链接删除成功', 'success');
          fetchQuickLinks();
        } else {
          emit('show-message', '删除失败', 'error');
        }
      } catch (error) {
        console.error('删除快捷链接失败:', error);
        emit('show-message', '删除快捷链接失败', 'error');
      }
    };

    // 关闭模态框
    const closeModal = () => {
      showAddModal.value = false;
      showEditModal.value = false;
      linkForm.value = {
        title: '',
        url: '',
        icon: '',
        sort_order: 0,
        requires_auth: false,
        is_active: true
      };
      editingId.value = null;
    };

    // 获取自定义页面列表
    const fetchCustomPages = async () => {
      loadingPages.value = true;
      try {
        const params = {
          show_all: true,
          per_page: 100
        };
        if (pageSearch.value) {
          params.search = pageSearch.value;
        }
        const data = await apiService.getPages(params);
        customPages.value = data.pages || [];
      } catch (error) {
        console.error('获取页面列表失败:', error);
        emit('show-message', '获取页面列表失败', 'error');
      } finally {
        loadingPages.value = false;
      }
    };

    // 搜索页面（防抖）
    const searchPages = () => {
      if (searchTimeout) {
        clearTimeout(searchTimeout);
      }
      searchTimeout = setTimeout(() => {
        fetchCustomPages();
      }, 300);
    };

    // 选择页面
    const selectPage = (page) => {
      linkForm.value.url = `/pages/${page.slug}`;
      emit('show-message', `已选择页面：${page.title}`, 'success');
      closePageSelector();
    };

    // 打开页面选择器
    const openPageSelector = () => {
      showPageSelector.value = true;
      pageSearch.value = '';
      fetchCustomPages();
    };

    // 关闭页面选择器
    const closePageSelector = () => {
      showPageSelector.value = false;
      pageSearch.value = '';
      customPages.value = [];
    };

    onMounted(() => {
      fetchQuickLinks();
    });

    return {
      quickLinks,
      showAddModal,
      showEditModal,
      searchQuery,
      currentPage,
      totalPages,
      total,
      linkForm,
      showPageSelector,
      customPages,
      pageSearch,
      loadingPages,
      handleSearch,
      goToPage,
      fetchQuickLinks,
      editLink,
      saveLink,
      toggleLinkStatus,
      confirmDeleteLink,
      deleteLink,
      closeModal,
      searchPages,
      selectPage,
      openPageSelector,
      closePageSelector
    };
  }
};
</script>
