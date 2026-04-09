<template>
  <div class="space-y-6">
    <!-- 页面标题 -->
    <div class="flex flex-col sm:flex-row sm:justify-between sm:items-center gap-4">
      <h2 class="text-3xl font-bold text-content">页面管理</h2>
      <button
        @click="showAddModal = true"
        class="inline-flex items-center gap-2 px-6 py-3 bg-primary text-white rounded-xl hover:bg-primary-dark transition-all duration-200 shadow-lg hover:shadow-xl"
      >
        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/>
        </svg>
        新增页面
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
            placeholder="搜索页面标题或别名..."
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
        </div>
      </div>
    </div>

    <!-- 页面列表 -->
    <div class="bg-container rounded-2xl shadow-md overflow-hidden">
      <!-- 加载状态 -->
      <div v-if="loading" class="px-6 py-12 text-center">
        <div class="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
        <p class="mt-4 text-muted">加载中...</p>
      </div>
      
      <!-- 错误状态 -->
      <div v-else-if="error" class="px-6 py-12 text-center">
        <svg class="w-16 h-16 mx-auto mb-4 text-error opacity-50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/>
        </svg>
        <p class="text-lg text-error mb-4">{{ error }}</p>
        <button @click="fetchPages" class="px-4 py-2 bg-primary text-white rounded-lg hover:bg-primary-dark transition-all duration-200">
          重试
        </button>
      </div>
      
      <!-- 数据表格 -->
      <div v-else class="overflow-x-auto">
        <table class="w-full">
          <thead class="bg-surface border-b border-divider">
            <tr>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">ID</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">标题</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">别名</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">浏览次数</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">需登录</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">状态</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">更新时间</th>
              <th class="px-6 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">操作</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-divider">
            <tr v-for="page in pages" :key="page.id" class="hover:bg-surface transition-colors duration-150">
              <td class="px-6 py-4 whitespace-nowrap">
                <span class="text-sm font-semibold text-primary">#{{ page.id }}</span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <div class="font-medium text-content">{{ page.title }}</div>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <code class="text-sm text-muted bg-surface px-2 py-1 rounded">{{ page.slug }}</code>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <span class="text-sm text-content">{{ page.view_count || 0 }}</span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <span :class="['px-3 py-1 text-xs font-medium rounded-full', page.requires_auth ? 'bg-surface-warning text-highlight-warning' : 'bg-surface-success text-highlight-success']">
                  {{ page.requires_auth ? '是' : '否' }}
                </span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <span :class="['px-3 py-1 text-xs font-medium rounded-full', page.is_active ? 'bg-surface-success text-highlight-success' : 'bg-surface-neutral text-muted']">
                  {{ page.is_active ? '已启用' : '已禁用' }}
                </span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap">
                <span class="text-sm text-muted">{{ formatDate(page.updated_at) }}</span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap text-sm">
                <div class="flex items-center gap-2">
                  <button
                    @click="previewPage(page)"
                    class="text-info hover:text-info-dark transition-colors duration-150"
                    title="预览"
                  >
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/>
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"/>
                    </svg>
                  </button>
                  <button
                    @click="togglePageStatus(page)"
                    :class="['transition-colors duration-150', page.is_active ? 'text-warning hover:text-warning-dark' : 'text-success hover:text-success-dark']"
                    :title="page.is_active ? '禁用' : '启用'"
                  >
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path v-if="page.is_active" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M18.364 18.364A9 9 0 005.636 5.636m12.728 12.728A9 9 0 015.636 5.636m12.728 12.728L5.636 5.636"/>
                      <path v-else stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/>
                    </svg>
                  </button>
                  <button
                    @click="editPage(page)"
                    class="text-primary hover:text-primary-dark transition-colors duration-150"
                    title="编辑"
                  >
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"/>
                    </svg>
                  </button>
                  <button
                    @click="confirmDeletePage(page)"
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
            <tr v-if="pages.length === 0">
              <td colspan="8" class="px-6 py-12 text-center text-muted">
                <svg class="w-16 h-16 mx-auto mb-4 text-muted opacity-50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 21h10a2 2 0 002-2V9.414a1 1 0 00-.293-.707l-5.414-5.414A1 1 0 0012.586 3H7a2 2 0 00-2 2v14a2 2 0 002 2z"/>
                </svg>
                <p class="text-lg">暂无页面数据</p>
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

    <!-- 新增/编辑页面模态框 -->
    <div v-if="showAddModal || showEditModal" class="fixed inset-0 bg-black bg-opacity-50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="bg-container rounded-2xl shadow-2xl max-w-4xl w-full max-h-[90vh] overflow-y-auto">
        <div class="border-b border-divider px-6 py-4 flex justify-between items-center sticky top-0 bg-container z-10">
          <h3 class="text-2xl font-bold text-content">{{ showEditModal ? '编辑页面' : '新增页面' }}</h3>
          <button @click="closeModal" class="text-muted hover:text-content transition-colors">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <div class="p-6 space-y-6">
          <!-- 标题 -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">页面标题 *</label>
            <input
              v-model="pageForm.title"
              type="text"
              placeholder="请输入页面标题"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
            />
          </div>

          <!-- 别名 -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">页面别名 *</label>
            <input
              v-model="pageForm.slug"
              type="text"
              placeholder="请输入页面别名（如：about-us）"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
            />
            <p class="mt-1 text-xs text-muted">别名用于URL访问，只能包含字母、数字和连字符</p>
          </div>

          <!-- 内容 -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">页面内容 *</label>
            <div class="border border-divider rounded-lg overflow-hidden bg-white">
              <Toolbar
                :editor="editorRef"
                :defaultConfig="toolbarConfig"
                :mode="'default'"
                class="border-b border-divider"
              />
              <Editor
                v-model="pageForm.content"
                :defaultConfig="editorConfig"
                :mode="'default'"
                @onCreated="handleCreated"
                class="min-h-[400px] max-h-[600px] overflow-y-auto"
              />
            </div>
            <p class="mt-1 text-xs text-muted">支持富文本编辑，可插入图片、链接等</p>
          </div>

          <!-- 需登录、状态 -->
          <div class="grid grid-cols-2 gap-4">
            <div>
              <label class="block text-sm font-medium text-content mb-2">需要登录</label>
              <select
                v-model="pageForm.requires_auth"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
              >
                <option :value="false">否</option>
                <option :value="true">是</option>
              </select>
            </div>
            <div>
              <label class="block text-sm font-medium text-content mb-2">状态</label>
              <select
                v-model="pageForm.is_active"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
              >
                <option :value="true">启用</option>
                <option :value="false">禁用</option>
              </select>
            </div>
          </div>
        </div>

        <div class="border-t border-divider px-6 py-4 flex justify-between items-center sticky bottom-0 bg-container">
          <button
            v-if="!showEditModal"
            @click="fillTestData"
            class="px-6 py-2.5 border border-primary text-primary rounded-lg hover:bg-primary hover:text-white transition-all duration-200"
          >
            <svg class="w-5 h-5 inline-block mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"/>
            </svg>
            填充测试数据
          </button>
          <div v-else></div>
          <div class="flex gap-3">
            <button
              @click="closeModal"
              class="px-6 py-2.5 border border-divider text-content rounded-lg hover:bg-surface transition-all duration-200"
            >
              取消
            </button>
            <button
              @click="savePage"
              class="px-6 py-2.5 bg-primary text-white rounded-lg hover:bg-primary-dark transition-all duration-200 shadow-md hover:shadow-lg"
            >
              保存
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted, shallowRef, onBeforeUnmount } from 'vue';
import { Editor, Toolbar } from '@wangeditor/editor-for-vue';
import '@wangeditor/editor/dist/css/style.css';

export default {
  name: 'PageManagement',
  components: {
    Editor,
    Toolbar
  },
  emits: ['show-message', 'confirm'],
  setup(props, { emit }) {
    const pages = ref([]);
    const showAddModal = ref(false);
    const showEditModal = ref(false);
    const searchQuery = ref('');
    const currentPage = ref(1);
    const totalPages = ref(1);
    const total = ref(0);
    const perPage = ref(10);
    const loading = ref(false);
    const error = ref(null);
    
    const pageForm = ref({
      title: '',
      slug: '',
      content: '',
      requires_auth: false,
      is_active: true
    });
    const editingId = ref(null);

    // 富文本编辑器配置
    const editorRef = shallowRef();
    const toolbarConfig = {
      toolbarKeys: [
        'headerSelect',
        'bold',
        'italic',
        'underline',
        'through',
        '|',
        'color',
        'bgColor',
        'fontSize',
        'fontFamily',
        '|',
        'bulletedList',
        'numberedList',
        'todo',
        '|',
        'emotion',
        'insertLink',
        'insertImage',
        'insertTable',
        'codeBlock',
        'divider',
        '|',
        'undo',
        'redo',
        '|',
        'fullScreen'
      ]
    };
    const editorConfig = {
      placeholder: '请输入页面内容...',
      MENU_CONF: {
        uploadImage: {
          server: 'http://localhost:5000/api/upload',
          fieldName: 'file',
          headers: {
            Authorization: `Bearer ${localStorage.getItem('access_token')}`
          },
          maxFileSize: 5 * 1024 * 1024, // 5MB
          allowedFileTypes: ['image/jpeg', 'image/png', 'image/gif', 'image/webp'],
          customInsert(res, insertFn) {
            if (res && res.url) {
              insertFn(res.url, res.alt || '', res.href || '');
            }
          }
        }
      }
    };

    // 编辑器创建回调
    const handleCreated = (editor) => {
      editorRef.value = editor;
    };

    // 格式化日期
    const formatDate = (dateString) => {
      if (!dateString) return '-';
      const date = new Date(dateString);
      return date.toLocaleString('zh-CN', { 
        year: 'numeric', 
        month: '2-digit', 
        day: '2-digit',
        hour: '2-digit',
        minute: '2-digit'
      });
    };

    // 获取页面列表
    const fetchPages = async () => {
      loading.value = true;
      error.value = null;
      
      try {
        const params = new URLSearchParams({
          page: currentPage.value,
          per_page: perPage.value,
          show_all: 'true'
        });
        
        if (searchQuery.value) {
          params.append('search', searchQuery.value);
        }
        
        const response = await fetch(`http://localhost:5000/api/pages/?${params}`, {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('access_token')}`
          }
        });
        
        if (!response.ok) {
          if (response.status === 403) {
            throw new Error('无权限访问，请确认您是管理员');
          } else if (response.status === 401) {
            throw new Error('请先登录');
          }
          throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        console.log('API Response:', data); // 调试日志
        
        pages.value = data.pages || [];
        total.value = data.total || 0;
        totalPages.value = data.total_pages || 1;
        currentPage.value = data.current_page || 1;
        
        console.log('Parsed data:', { 
          pagesCount: pages.value.length, 
          total: total.value, 
          totalPages: totalPages.value,
          currentPage: currentPage.value
        }); // 调试日志
        
      } catch (err) {
        console.error('获取页面列表失败:', err);
        error.value = err.message || '获取页面列表失败';
        emit('show-message', error.value, 'error');
        pages.value = [];
      } finally {
        loading.value = false;
      }
    };

    // 搜索
    const handleSearch = () => {
      currentPage.value = 1;
      fetchPages();
    };

    // 分页
    const goToPage = (page) => {
      if (page >= 1 && page <= totalPages.value) {
        currentPage.value = page;
        fetchPages();
      }
    };

    // 编辑页面
    const editPage = async (page) => {
      try {
        loading.value = true;
        // 获取完整的页面数据
        const response = await fetch(`http://localhost:5000/api/pages/${page.slug}`);
        
        if (!response.ok) {
          throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        
        editingId.value = data.id;
        pageForm.value = {
          title: data.title,
          slug: data.slug,
          content: data.content || '',
          requires_auth: data.requires_auth || false,
          is_active: data.is_active
        };
        showEditModal.value = true;
      } catch (err) {
        console.error('获取页面详情失败:', err);
        emit('show-message', '获取页面详情失败', 'error');
      } finally {
        loading.value = false;
      }
    };

    // 保存页面
    const savePage = async () => {
      if (!pageForm.value.title.trim()) {
        emit('show-message', '请输入页面标题', 'error');
        return;
      }
      if (!pageForm.value.slug.trim()) {
        emit('show-message', '请输入页面别名', 'error');
        return;
      }
      if (!pageForm.value.content.trim()) {
        emit('show-message', '请输入页面内容', 'error');
        return;
      }

      try {
        const url = showEditModal.value 
          ? `http://localhost:5000/api/pages/${editingId.value}`
          : 'http://localhost:5000/api/pages/';
        
        const response = await fetch(url, {
          method: showEditModal.value ? 'PUT' : 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${localStorage.getItem('access_token')}`
          },
          body: JSON.stringify(pageForm.value)
        });

        if (response.ok) {
          emit('show-message', showEditModal.value ? '页面更新成功' : '页面创建成功', 'success');
          closeModal();
          fetchPages();
        } else {
          const data = await response.json();
          emit('show-message', data.message || '保存失败', 'error');
        }
      } catch (error) {
        console.error('保存页面失败:', error);
        emit('show-message', '保存页面失败', 'error');
      }
    };

    // 切换页面状态
    const togglePageStatus = async (page) => {
      try {
        const response = await fetch(`http://localhost:5000/api/pages/${page.id}`, {
          method: 'PUT',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${localStorage.getItem('access_token')}`
          },
          body: JSON.stringify({ is_active: !page.is_active })
        });

        if (response.ok) {
          emit('show-message', `页面已${page.is_active ? '禁用' : '启用'}`, 'success');
          fetchPages();
        } else {
          emit('show-message', '更新状态失败', 'error');
        }
      } catch (error) {
        console.error('更新页面状态失败:', error);
        emit('show-message', '更新页面状态失败', 'error');
      }
    };

    // 预览页面
    const previewPage = (page) => {
      // 构建完整的预览URL
      const baseUrl = window.location.origin; // 获取当前域名和端口
      const previewUrl = `${baseUrl}/pages/${page.slug}`;
      
      console.log('=== 预览页面调试信息 ===');
      console.log('Page 对象:', page);
      console.log('Slug:', page.slug);
      console.log('Base URL:', baseUrl);
      console.log('完整预览URL:', previewUrl);
      
      // 尝试在新标签页中打开页面预览
      try {
        const newWindow = window.open(previewUrl, '_blank', 'noopener,noreferrer');
        
        // 检查是否被浏览器阻止
        if (!newWindow || newWindow.closed || typeof newWindow.closed === 'undefined') {
          console.warn('弹出窗口被阻止');
          // 备用方案：使用当前窗口跳转
          if (confirm(`浏览器阻止了弹出窗口。\n\n点击“确定”在当前窗口打开预览（将离开管理页面）\n点击“取消”复制链接地址`)) {
            window.location.href = previewUrl;
          } else {
            // 复制到剪贴板
            navigator.clipboard.writeText(previewUrl).then(() => {
              emit('show-message', `预览链接已复制：${previewUrl}`, 'info');
            }).catch(() => {
              emit('show-message', `预览链接：${previewUrl}`, 'info');
            });
          }
        } else {
          console.log('预览窗口成功打开');
          emit('show-message', '预览窗口已打开', 'success');
        }
      } catch (err) {
        console.error('打开预览窗口失败:', err);
        emit('show-message', '无法打开预览窗口', 'error');
      }
    };

    // 确认删除页面
    const confirmDeletePage = (page) => {
      emit('confirm', {
        message: `确定要删除页面"${page.title}"吗？`,
        onConfirm: () => deletePage(page.id)
      });
    };

    // 删除页面
    const deletePage = async (id) => {
      try {
        const response = await fetch(`http://localhost:5000/api/pages/${id}`, {
          method: 'DELETE',
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('access_token')}`
          }
        });

        if (response.ok) {
          emit('show-message', '页面删除成功', 'success');
          fetchPages();
        } else {
          emit('show-message', '删除失败', 'error');
        }
      } catch (error) {
        console.error('删除页面失败:', error);
        emit('show-message', '删除页面失败', 'error');
      }
    };

   // 关闭模态框
    const closeModal = () => {
      showAddModal.value = false;
      showEditModal.value = false;
      pageForm.value = {
        title: '',
        slug: '',
        content: '',
        requires_auth: false,
        is_active: true
      };
      editingId.value = null;
      // 清空编辑器内容
      if (editorRef.value) {
        editorRef.value.clear();
      }
    };

    // 填充测试数据
    const fillTestData = () => {
      const testData = {
        about: {
          title: '关于我们',
          slug: 'about-us',
          content: `<h1>关于咖啡机商城</h1>
<p>欢迎来到<strong>咖啡机商城</strong>，您值得信赖的高品质咖啡设备供应商。</p>

<h2>我们的故事</h2>
<p>自2010年成立以来，我们一直致力于为咖啡爱好者和专业咖啡师提供最优质的咖啡机设备。我们深知一杯完美咖啡的重要性，因此精心挑选每一款产品，确保它们能够满足您对品质的追求。</p>

<h2>我们的使命</h2>
<ul>
  <li>提供高品质的咖啡机设备</li>
  <li>为客户提供专业的咨询服务</li>
  <li>传播咖啡文化，提升咖啡体验</li>
  <li>建立长期互信的客户关系</li>
</ul>

<h2>为什么选择我们</h2>
<ol>
  <li><strong>品质保证</strong>：所有产品均来自知名品牌，经过严格质检</li>
  <li><strong>专业服务</strong>：资深咖啡师团队提供选购建议和使用指导</li>
  <li><strong>售后无忧</strong>：完善的售后服务体系，让您购买无忧</li>
  <li><strong>价格优惠</strong>：厂家直供，省去中间环节，价格更实惠</li>
</ol>

<blockquote>
  <p>"每一杯咖啡都是一次独特的体验，我们帮您找到最适合的那一款设备。"</p>
  <p style="text-align: right;">—— 创始人致辞</p>
</blockquote>

<h2>联系我们</h2>
<p>如果您有任何问题或建议，欢迎随时联系我们：</p>
<ul>
  <li>📧 邮箱：info@coffeemachine.com</li>
  <li>📱 电话：400-888-8888</li>
  <li>📍 地址：北京市朝阳区咖啡街123号</li>
</ul>`,
          requires_auth: false,
          is_active: true
        },
        help: {
          title: '帮助中心',
          slug: 'help-center',
          content: `<h1>帮助中心</h1>
<p>欢迎来到帮助中心，这里有您可能需要的所有信息。</p>

<h2>常见问题</h2>

<h3>1. 如何选购适合自己的咖啡机？</h3>
<p>选购咖啡机需要考虑以下几个因素：</p>
<ul>
  <li><strong>使用场景</strong>：家用还是商用？</li>
  <li><strong>预算范围</strong>：确定您的价格区间</li>
  <li><strong>咖啡类型</strong>：意式、美式、还是滴滤？</li>
  <li><strong>使用频率</strong>：每天使用次数多少？</li>
</ul>

<h3>2. 如何保养咖啡机？</h3>
<ol>
  <li>每天使用后及时清洁</li>
  <li>定期更换滤网和密封圈</li>
  <li>使用专业除垢剂除垢</li>
  <li>避免使用过硬的水</li>
</ol>

<h3>3. 订单配送需要多久？</h3>
<p>一般情况下：</p>
<ul>
  <li>同城：1-2个工作日</li>
  <li>省内：2-3个工作日</li>
  <li>跨省：3-5个工作日</li>
</ul>

<h3>4. 退换货政策是什么？</h3>
<p>我们提供<strong>7天无理由退换货</strong>服务：</p>
<ul>
  <li>商品未使用且包装完好</li>
  <li>保留完整配件和发票</li>
  <li>非人为损坏</li>
</ul>

<h2>购物流程</h2>
<p>完整的购物流程如下：</p>
<ol>
  <li>浏览商品，选择心仪的咖啡机</li>
  <li>加入购物车或直接购买</li>
  <li>填写收货信息</li>
  <li>选择支付方式完成支付</li>
  <li>等待发货</li>
  <li>收货验货</li>
  <li>评价商品</li>
</ol>

<div style="background-color: #f0f9ff; padding: 16px; border-left: 4px solid #3b82f6; margin: 20px 0;">
  <p><strong>💡 温馨提示</strong></p>
  <p>如果您在使用过程中遇到任何问题，可以随时联系我们的客服团队，我们将竭诚为您服务！</p>
</div>

<h2>联系客服</h2>
<p>客服工作时间：周一至周日 9:00-21:00</p>
<ul>
  <li>在线客服：点击右下角在线咨询</li>
  <li>客服热线：400-888-8888</li>
  <li>客服邮箱：support@coffeemachine.com</li>
</ul>`,
          requires_auth: false,
          is_active: true
        },
        privacy: {
          title: '隐私政策',
          slug: 'privacy-policy',
          content: `<h1>隐私政策</h1>
<p><em>最后更新日期：2024年12月</em></p>

<h2>引言</h2>
<p>咖啡机商城（以下简称"我们"）非常重视用户的隐私保护。本隐私政策旨在帮助您了解我们如何收集、使用、存储和保护您的个人信息。</p>

<h2>1. 信息收集</h2>
<p>我们可能收集以下类型的信息：</p>

<h3>1.1 您主动提供的信息</h3>
<ul>
  <li>注册账号时的基本信息（用户名、邮箱、手机号）</li>
  <li>下单时的收货信息（姓名、地址、联系方式）</li>
  <li>支付信息（通过安全的第三方支付平台）</li>
  <li>评价和反馈内容</li>
</ul>

<h3>1.2 自动收集的信息</h3>
<ul>
  <li>设备信息（IP地址、浏览器类型、操作系统）</li>
  <li>访问日志（访问时间、页面浏览记录）</li>
  <li>Cookie和类似技术</li>
</ul>

<h2>2. 信息使用</h2>
<p>我们使用收集的信息用于：</p>
<ol>
  <li>处理您的订单和配送</li>
  <li>提供客户服务和技术支持</li>
  <li>改进我们的产品和服务</li>
  <li>发送订单更新和营销信息（您可以随时取消订阅）</li>
  <li>防止欺诈和保障安全</li>
</ol>

<h2>3. 信息保护</h2>
<p>我们采取多种安全措施保护您的信息：</p>
<ul>
  <li>🔒 使用SSL加密传输敏感数据</li>
  <li>🔐 定期进行安全审计和漏洞扫描</li>
  <li>👥 限制员工访问权限</li>
  <li>💾 定期备份数据</li>
</ul>

<h2>4. 信息共享</h2>
<p>除以下情况外，我们不会与第三方共享您的个人信息：</p>
<ul>
  <li>经您明确同意</li>
  <li>为完成订单配送（与物流公司共享配送信息）</li>
  <li>法律法规要求</li>
  <li>保护我们的合法权益</li>
</ul>

<h2>5. 您的权利</h2>
<p>您对自己的个人信息享有以下权利：</p>
<ul>
  <li>✅ 访问和更新您的个人信息</li>
  <li>✅ 删除您的账户和个人数据</li>
  <li>✅ 撤回同意</li>
  <li>✅ 导出您的数据</li>
</ul>

<h2>6. Cookie政策</h2>
<p>我们使用Cookie来改善用户体验。您可以通过浏览器设置管理Cookie偏好。</p>

<h2>7. 未成年人保护</h2>
<p>我们的服务不面向18岁以下的未成年人。如果您是未成年人的监护人，发现未成年人向我们提供了个人信息，请联系我们。</p>

<h2>8. 政策更新</h2>
<p>我们可能会不时更新本隐私政策。更新后的政策将在网站上公布，重大变更会通过邮件或站内通知告知您。</p>

<h2>9. 联系我们</h2>
<p>如果您对本隐私政策有任何疑问或建议，请通过以下方式联系我们：</p>
<ul>
  <li>📧 邮箱：privacy@coffeemachine.com</li>
  <li>📱 电话：400-888-8888</li>
  <li>📍 地址：北京市朝阳区咖啡街123号</li>
</ul>

<hr>
<p style="text-align: center; color: #999; font-size: 14px;">本政策的解释权归咖啡机商城所有</p>`,
          requires_auth: false,
          is_active: true
        }
      };

      // 根据当前模态框状态填充对应数据
      const templates = Object.values(testData);
      const randomTemplate = templates[Math.floor(Math.random() * templates.length)];
      
      pageForm.value.title = randomTemplate.title;
      pageForm.value.slug = randomTemplate.slug;
      pageForm.value.content = randomTemplate.content;
      pageForm.value.requires_auth = randomTemplate.requires_auth;
      pageForm.value.is_active = randomTemplate.is_active;

      emit('show-message', '已填充测试数据', 'success');
    };

    onMounted(() => {
      fetchPages();
    });

    // 组件卸载时销毁编辑器
    onBeforeUnmount(() => {
      if (editorRef.value) {
        editorRef.value.destroy();
      }
    });

    return {
      pages,
      showAddModal,
      showEditModal,
      searchQuery,
      currentPage,
      totalPages,
      total,
      loading,
      error,
      pageForm,
      editorRef,
      toolbarConfig,
      editorConfig,
      handleCreated,
      formatDate,
      handleSearch,
      goToPage,
      fetchPages,
      editPage,
      savePage,
      togglePageStatus,
      previewPage,
      confirmDeletePage,
      deletePage,
      closeModal,
      fillTestData
    };
  }
};
</script>

<style scoped>
/* wangEditor 样式优化 */
:deep(.w-e-toolbar) {
  background-color: #f8f9fa !important;
  border-bottom: 1px solid #e5e7eb !important;
}

:deep(.w-e-text-container) {
  background-color: #ffffff !important;
}

:deep(.w-e-text-placeholder) {
  color: #9ca3af !important;
}

/* 暗色模式适配 */
.dark :deep(.w-e-toolbar) {
  background-color: #374151 !important;
  border-bottom: 1px solid #4b5563 !important;
}

.dark :deep(.w-e-text-container) {
  background-color: #1f2937 !important;
  color: #f3f4f6 !important;
}

.dark :deep(.w-e-text-placeholder) {
  color: #6b7280 !important;
}
</style>
