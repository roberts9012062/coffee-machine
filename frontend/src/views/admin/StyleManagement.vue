<template>
  <div class="bg-container rounded-lg shadow-sm">
    <div class="px-6 py-5 border-b border-light flex justify-between items-center">
      <h2 class="text-2xl font-bold text-title">风格管理</h2>
      <div class="flex gap-3">
        <label class="inline-flex items-center gap-2 px-5 py-2.5 bg-gradient-to-r from-gray-50 to-gray-100 hover:from-gray-100 hover:to-gray-200 border border-gray-300 text-gray-700 rounded-xl font-medium transition-all duration-200 shadow-sm hover:shadow-md cursor-pointer group">
          <svg class="w-5 h-5 text-gray-600 group-hover:text-gray-800 transition-colors" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12"/>
          </svg>
          <input type="file" class="hidden" accept=".json" @change="handleImport">
          <span>导入风格</span>
        </label>
        <button @click="showCreateModal = true" class="inline-flex items-center gap-2 px-5 py-2.5 bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-700 hover:to-indigo-700 text-white rounded-xl font-medium transition-all duration-200 shadow-md hover:shadow-lg transform hover:-translate-y-0.5">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/>
          </svg>
          <span>创建风格</span>
        </button>
      </div>
    </div>

    <!-- Theme List -->
    <div class="p-6">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        <div v-for="theme in themes" :key="theme.id" 
             class="border border-light rounded-lg p-4 hover:shadow-md transition-shadow relative"
             :class="{'ring-2 ring-primary-main': theme.is_active}">
          
          <div class="flex justify-between items-start mb-2">
            <div>
              <h3 class="font-bold text-title text-lg flex items-center">
                {{ theme.name }}
                <span v-if="theme.is_default" class="ml-2 text-xs px-2 py-0.5 rounded-full bg-blue-100 text-blue-800 font-medium">
                  默认
                </span>
              </h3>
              <div class="flex items-center space-x-2">
                <p class="text-sm text-muted">v{{ theme.version }}</p>
                <span class="text-xs px-2 py-0.5 rounded-full bg-light text-muted uppercase">
                  {{ theme.scope }}
                </span>
              </div>
            </div>
            <div v-if="theme.is_active" class="bg-green-100 text-green-800 text-xs px-2 py-1 rounded-full font-medium">
              当前使用
            </div>
          </div>
          
          <p class="text-content text-sm mb-4 h-10 overflow-hidden">{{ theme.description || '暂无描述' }}</p>
          
          <div class="flex justify-between items-center mt-4">
            <button @click="editTheme(theme)" class="text-primary hover:text-primary-dark text-sm font-medium">
              编辑配置
            </button>
            <div class="flex space-x-2">
              <button v-if="!theme.is_active" @click="activateTheme(theme)" class="text-success hover:text-success-dark text-sm font-medium" title="应用此风格">
                应用
              </button>
              <button @click="exportTheme(theme)" class="text-secondary hover:text-secondary-dark text-sm font-medium" title="导出">
                导出
              </button>
              <button v-if="!theme.is_active && !theme.is_default" @click="deleteTheme(theme)" class="text-error hover:text-error-dark text-sm font-medium" title="删除">
                删除
              </button>
              <span v-if="theme.is_default" class="text-xs text-muted italic" title="默认风格不可删除">
                (受保护)
              </span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Create/Edit Modal -->
    <div v-if="showCreateModal || showEditModal" class="fixed inset-0 z-50 overflow-y-auto" aria-labelledby="modal-title" role="dialog" aria-modal="true">
      <div class="flex items-end justify-center min-h-screen pt-4 px-4 pb-20 text-center sm:block sm:p-0">
        <div class="fixed inset-0 bg-gray-500 bg-opacity-75 transition-opacity" aria-hidden="true" @click="closeModal"></div>

        <span class="hidden sm:inline-block sm:align-middle sm:h-screen" aria-hidden="true">&#8203;</span>

        <div class="inline-block align-bottom bg-container rounded-lg text-left overflow-hidden shadow-xl transform transition-all sm:my-8 sm:align-middle sm:max-w-4xl sm:w-full">
          <div class="px-4 pt-5 pb-4 sm:p-6 sm:pb-4">
            <div class="sm:flex sm:items-start">
              <div class="mt-3 text-center sm:mt-0 sm:ml-4 sm:text-left w-full">
                <h3 class="text-lg leading-6 font-medium text-title" id="modal-title">
                  {{ showEditModal ? '编辑风格' : '创建新风格' }}
                </h3>
                
                <!-- Basic Info -->
                <div class="mt-4 grid grid-cols-1 gap-4 sm:grid-cols-2">
                  <div>
                    <label class="block text-sm font-medium text-content">风格名称</label>
                    <input type="text" v-model="currentTheme.name" class="mt-1 block w-full border border-medium rounded-md shadow-sm py-2 px-3 focus:outline-none focus:ring-primary focus:border-primary sm:text-sm bg-input text-content">
                  </div>
                  <div>
                    <label class="block text-sm font-medium text-content">版本号</label>
                    <input type="text" v-model="currentTheme.version" class="mt-1 block w-full border border-medium rounded-md shadow-sm py-2 px-3 focus:outline-none focus:ring-primary focus:border-primary sm:text-sm bg-input text-content">
                  </div>
                  <div>
                    <label class="block text-sm font-medium text-content">应用范围</label>
                    <select v-model="currentTheme.scope" class="mt-1 block w-full border border-medium rounded-md shadow-sm py-2 px-3 focus:outline-none focus:ring-primary focus:border-primary sm:text-sm bg-input text-content">
                      <option value="global">全站 (Global)</option>
                      <option value="admin">仅后台 (Admin Only)</option>
                      <option value="frontend">仅前台 (Frontend Only)</option>
                    </select>
                  </div>
                  <div>
                    <label class="block text-sm font-medium text-content">描述</label>
                    <input type="text" v-model="currentTheme.description" class="mt-1 block w-full border border-medium rounded-md shadow-sm py-2 px-3 focus:outline-none focus:ring-primary focus:border-primary sm:text-sm bg-input text-content">
                  </div>
                </div>

                <!-- Variable Editor -->
                <div class="mt-6">
                  <h4 class="font-medium text-title mb-3">颜色变量配置</h4>
                  <div class="mb-4 flex items-center space-x-3">
                    <label class="flex items-center space-x-2">
                      <input type="checkbox" v-model="currentTheme.is_default">
                      <span class="text-sm text-content">设为系统默认风格模板</span>
                    </label>
                    <button v-if="currentTheme.id" @click="publishTheme" class="btn btn-sm btn-primary">发布到前台</button>
                  </div>
                  <div class="h-96 overflow-y-auto border border-medium rounded-md p-4">
                    <div v-for="(group, groupName) in variableGroups" :key="groupName" class="mb-6">
                      <h5 class="text-sm font-bold text-muted uppercase tracking-wider mb-3 border-b border-light pb-1">{{ groupName }}</h5>
                      <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                        <div v-for="variable in group" :key="variable.key" class="flex items-center space-x-3">
                          <input type="color" v-model="currentTheme.variables[variable.key]" class="h-8 w-8 rounded cursor-pointer border-0 p-0">
                          <div class="flex-1">
                            <label class="block text-xs font-medium text-muted">{{ variable.label }}</label>
                            <input type="text" v-model="currentTheme.variables[variable.key]" class="mt-1 block w-full text-xs border border-medium rounded px-2 py-1 bg-input text-content">
                          </div>
                        </div>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
          <div class="bg-secondary px-4 py-3 sm:px-6 sm:flex sm:flex-row-reverse">
            <button type="button" class="w-full inline-flex justify-center rounded-md border border-transparent shadow-sm px-4 py-2 bg-primary text-base font-medium text-white hover:bg-primary-dark focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary sm:ml-3 sm:w-auto sm:text-sm" @click="saveTheme">
              保存
            </button>
            <button type="button" class="mt-3 w-full inline-flex justify-center rounded-md border border-medium shadow-sm px-4 py-2 bg-white text-base font-medium text-content hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500 sm:mt-0 sm:ml-3 sm:w-auto sm:text-sm" @click="closeModal">
              取消
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- 版本历史与预览 -->
    <div class="px-6 pb-6">
      <div v-if="showEditModal && currentTheme.id" class="grid grid-cols-1 lg:grid-cols-2 gap-6 mt-6">
        <div class="border border-light rounded-lg p-4">
          <h4 class="font-bold text-title mb-3">版本历史</h4>
          <div v-if="versions.length === 0" class="text-sm text-muted">暂无版本历史</div>
          <div v-else class="space-y-2">
            <div v-for="v in versions" :key="v.id" class="flex items-center justify-between border border-light rounded px-3 py-2">
              <div>
                <div class="font-medium text-title">v{{ v.version }}</div>
                <div class="text-xs text-muted">{{ new Date(v.created_at).toLocaleString() }}</div>
              </div>
              <button @click="rollback(v)" class="btn btn-sm btn-secondary">回滚</button>
            </div>
          </div>
        </div>
        <div class="border border-light rounded-lg p-4">
          <h4 class="font-bold text-title mb-3">风格预览</h4>
          <div class="space-y-4">
            <div class="p-4 rounded border border-medium" style="background: var(--color-bg-container); color: var(--color-text-content)">
              <div class="text-lg font-bold" style="color: var(--color-text-title)">标题</div>
              <p>正文内容示例</p>
              <button class="px-3 py-2 rounded text-white" style="background: var(--color-primary-main)">主按钮</button>
              <button class="ml-2 px-3 py-2 rounded text-white" style="background: var(--color-secondary-main)">次按钮</button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, watch } from 'vue';
import { apiService } from '@/services/api';

const themes = ref([]);
const showCreateModal = ref(false);
const showEditModal = ref(false);
const versions = ref([]);

const defaultVariables = {
  // 品牌色 - Primary
  '--color-primary-main': '#2563eb',
  '--color-primary-hover': '#1d4ed8',
  '--color-primary-active': '#1e40af',
  '--color-primary-light': '#eff6ff',
  
  // 品牌色 - Secondary
  '--color-secondary-main': '#64748b',
  '--color-secondary-hover': '#475569',
  '--color-secondary-active': '#334155',
  '--color-secondary-light': '#f1f5f9',
  
  // 品牌色 - Tertiary/Accent
  '--color-tertiary-main': '#f97316',
  '--color-tertiary-hover': '#ea580c',
  
  // 文字颜色
  '--color-text-title': '#111827',
  '--color-text-content': '#374151',
  '--color-text-muted': '#6b7280',
  '--color-text-placeholder': '#9ca3af',
  '--color-text-inverse': '#ffffff',
  
  // 背景颜色
  '--color-bg-body': '#f3f4f6',
  '--color-bg-container': '#ffffff',
  '--color-bg-surface': '#f9fafb',
  '--color-bg-secondary': '#f9fafb',
  '--color-bg-table-header': '#f9fafb',
  '--color-bg-overlay': 'rgba(0, 0, 0, 0.5)',
  '--color-bg-input': '#ffffff',
  
  // 边框颜色
  '--color-border-light': '#e5e7eb',
  '--color-border-medium': '#d1d5db',
  '--color-border-divider': '#e5e7eb',
  '--color-border-focus': '#2563eb',
  
  // 状态颜色 - 基础
  '--color-success': '#059669',
  '--color-warning': '#d97706',
  '--color-error': '#dc2626',
  '--color-info': '#2563eb',
  '--color-purple': '#7c3aed',
  
  // 状态颜色 - 表面/背景
  '--color-surface-success': '#ecfdf5',
  '--color-surface-warning': '#fffbeb',
  '--color-surface-error': '#fef2f2',
  '--color-surface-info': '#eff6ff',
  '--color-surface-purple': '#f5f3ff',
  
  // 状态颜色 - 高亮文字
  '--color-text-success-highlight': '#047857',
  '--color-text-warning-highlight': '#b45309',
  '--color-text-error-highlight': '#b91c1c',
  '--color-text-info-highlight': '#1d4ed8',
  '--color-text-purple-highlight': '#6d28d9',
  
  // 组件专用
  '--color-btn-disabled-bg': '#e5e7eb',
  '--color-btn-disabled-text': '#9ca3af'
};

const currentTheme = reactive({
  id: null,
  name: '',
  description: '',
  version: '1.0.0',
  scope: 'global',
  is_default: false,
  variables: { ...defaultVariables }
});

const variableGroups = {
  '品牌色 - 主色调 (Primary)': [
    { key: '--color-primary-main', label: '主色调 (Main)' },
    { key: '--color-primary-hover', label: '主色调悬停 (Hover)' },
    { key: '--color-primary-active', label: '主色调激活 (Active)' },
    { key: '--color-primary-light', label: '主色调浅色背景 (Light)' },
  ],
  '品牌色 - 次要色 (Secondary)': [
    { key: '--color-secondary-main', label: '次要色 (Main)' },
    { key: '--color-secondary-hover', label: '次要色悬停 (Hover)' },
    { key: '--color-secondary-active', label: '次要色激活 (Active)' },
    { key: '--color-secondary-light', label: '次要色浅色背景 (Light)' },
  ],
  '品牌色 - 强调色 (Tertiary)': [
    { key: '--color-tertiary-main', label: '强调色 (Main)' },
    { key: '--color-tertiary-hover', label: '强调色悬停 (Hover)' },
  ],
  '文字颜色 (Text Colors)': [
    { key: '--color-text-title', label: '标题文字 (Title)' },
    { key: '--color-text-content', label: '正文内容 (Content)' },
    { key: '--color-text-muted', label: '弱化文字 (Muted)' },
    { key: '--color-text-placeholder', label: '占位符文字 (Placeholder)' },
    { key: '--color-text-inverse', label: '反色文字 (Inverse)' },
  ],
  '背景颜色 (Background Colors)': [
    { key: '--color-bg-body', label: '页面背景 (Body)' },
    { key: '--color-bg-container', label: '容器背景 (Container)' },
    { key: '--color-bg-surface', label: '表面背景 (Surface)' },
    { key: '--color-bg-secondary', label: '次要背景 (Secondary)' },
    { key: '--color-bg-table-header', label: '表头背景 (Table Header)' },
    { key: '--color-bg-input', label: '输入框背景 (Input)' },
    { key: '--color-bg-overlay', label: '遮罩背景 (Overlay)' },
  ],
  '边框颜色 (Border Colors)': [
    { key: '--color-border-light', label: '浅色边框 (Light)' },
    { key: '--color-border-medium', label: '中等边框 (Medium)' },
    { key: '--color-border-divider', label: '分隔线 (Divider)' },
    { key: '--color-border-focus', label: '聚焦边框 (Focus)' },
  ],
  '状态颜色 - 基础 (Status Colors)': [
    { key: '--color-success', label: '成功状态 (Success)' },
    { key: '--color-warning', label: '警告状态 (Warning)' },
    { key: '--color-error', label: '错误状态 (Error)' },
    { key: '--color-info', label: '信息状态 (Info)' },
    { key: '--color-purple', label: '紫色状态 (Purple)' },
  ],
  '状态颜色 - 表面 (Status Surfaces)': [
    { key: '--color-surface-success', label: '成功表面 (Success Surface)' },
    { key: '--color-surface-warning', label: '警告表面 (Warning Surface)' },
    { key: '--color-surface-error', label: '错误表面 (Error Surface)' },
    { key: '--color-surface-info', label: '信息表面 (Info Surface)' },
    { key: '--color-surface-purple', label: '紫色表面 (Purple Surface)' },
  ],
  '状态颜色 - 高亮文字 (Status Highlights)': [
    { key: '--color-text-success-highlight', label: '成功高亮 (Success Highlight)' },
    { key: '--color-text-warning-highlight', label: '警告高亮 (Warning Highlight)' },
    { key: '--color-text-error-highlight', label: '错误高亮 (Error Highlight)' },
    { key: '--color-text-info-highlight', label: '信息高亮 (Info Highlight)' },
    { key: '--color-text-purple-highlight', label: '紫色高亮 (Purple Highlight)' },
  ],
  '组件专用 (Component Specific)': [
    { key: '--color-btn-disabled-bg', label: '禁用按钮背景 (Disabled Button BG)' },
    { key: '--color-btn-disabled-text', label: '禁用按钮文字 (Disabled Button Text)' },
  ]
};

const loadThemes = async () => {
  try {
    const response = await apiService.getThemes();
    // API返回的是分页对象，需要提取themes数组
    themes.value = response.themes || [];
  } catch (error) {
    console.error('Failed to load themes:', error);
  }
};

const closeModal = async () => {
  showCreateModal.value = false;
  showEditModal.value = false;
  resetCurrentTheme();
  
  // Revert preview changes by reloading active theme
  try {
    const activeTheme = await apiService.getActiveTheme();
    if (activeTheme && activeTheme.variables) {
      applyTheme(activeTheme.variables);
    } else {
      // If no active theme, clear properties (revert to default CSS)
      const root = document.documentElement;
      Object.keys(defaultVariables).forEach(key => {
        root.style.removeProperty(key);
      });
    }
  } catch (error) {
    console.error('Failed to revert theme preview:', error);
  }
};

const resetCurrentTheme = () => {
  currentTheme.id = null;
  currentTheme.name = '';
  currentTheme.description = '';
  currentTheme.version = '1.0.0';
  currentTheme.scope = 'global';
  currentTheme.is_default = false;
  currentTheme.variables = { ...defaultVariables };
};

const editTheme = (theme) => {
  currentTheme.id = theme.id;
  currentTheme.name = theme.name;
  currentTheme.description = theme.description;
  currentTheme.version = theme.version;
  currentTheme.scope = theme.scope || 'global';
  // Merge with default variables to ensure all keys exist
  currentTheme.variables = { ...defaultVariables, ...theme.variables };
  showEditModal.value = true;
};

const saveTheme = async () => {
  try {
    const data = {
      name: currentTheme.name,
      description: currentTheme.description,
      version: currentTheme.version,
      scope: currentTheme.scope,
      variables: currentTheme.variables,
      is_default: currentTheme.is_default
    };
    
    if (showEditModal.value && currentTheme.id) {
      await apiService.updateTheme(currentTheme.id, data);
    } else {
      await apiService.createTheme(data);
    }
    
    closeModal();
    loadThemes();
  } catch (error) {
    console.error('Failed to save theme:', error);
    alert('保存失败: ' + (error.response?.data?.message || error.message));
  }
};

const deleteTheme = async (theme) => {
  if (!confirm(`确定要删除风格 "${theme.name}" 吗？`)) return;
  
  try {
    await apiService.deleteTheme(theme.id);
    loadThemes();
  } catch (error) {
    console.error('Failed to delete theme:', error);
    alert('删除失败: ' + (error.response?.data?.message || error.message));
  }
};

const activateTheme = async (theme) => {
  try {
    await apiService.activateTheme(theme.id);
    await loadThemes();
    applyTheme(theme.variables);
    
    // 刷新页面以应用新风格CSS
    setTimeout(() => {
      window.location.reload();
    }, 300);
  } catch (error) {
    console.error('Failed to activate theme:', error);
    alert('应用失败: ' + (error.response?.data?.message || error.message));
  }
};

const applyTheme = (variables) => {
  const root = document.documentElement;
  Object.entries(variables).forEach(([key, value]) => {
    root.style.setProperty(key, value);
  });
};

const handleImport = async (event) => {
  const file = event.target.files[0];
  if (!file) return;
  
  try {
    await apiService.importTheme(file);
    loadThemes();
    event.target.value = ''; // Reset input
  } catch (error) {
    console.error('Failed to import theme:', error);
    alert('导入失败: ' + (error.response?.data?.message || error.message));
  }
};

const exportTheme = async (theme) => {
  try {
    const response = await apiService.exportTheme(theme.id);
    const url = window.URL.createObjectURL(new Blob([response]));
    const link = document.createElement('a');
    link.href = url;
    link.setAttribute('download', `${theme.name}_v${theme.version}.json`);
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  } catch (error) {
    console.error('Failed to export theme:', error);
    alert('导出失败');
  }
};

// Real-time preview when editing
watch(() => currentTheme.variables, (newVal) => {
  if (showCreateModal.value || showEditModal.value) {
    applyTheme(newVal);
  }
}, { deep: true });

onMounted(() => {
  loadThemes();
});

const loadVersions = async () => {
  if (!currentTheme.id) return;
  try {
    versions.value = await apiService.getThemeVersions(currentTheme.id);
  } catch (error) {
    console.error('Failed to load versions:', error);
  }
};

const rollback = async (v) => {
  if (!confirm(`确定回滚到版本 v${v.version}？`)) return;
  try {
    await apiService.rollbackTheme(currentTheme.id, v.id);
    const theme = await apiService.getTheme(currentTheme.id);
    currentTheme.variables = { ...defaultVariables, ...theme.variables };
    currentTheme.version = theme.version;
    await loadVersions();
    applyTheme(currentTheme.variables);
    
    // 刷新页面以应用回滚后的风格CSS
    setTimeout(() => {
      window.location.reload();
    }, 300);
  } catch (error) {
    console.error('Failed to rollback:', error);
    alert('回滚失败: ' + (error.response?.data?.message || error.message));
  }
};

const publishTheme = async () => {
  if (!currentTheme.id) return;
  try {
    await apiService.publishTheme(currentTheme.id);
    alert('已发布到前台');
  } catch (error) {
    console.error('Failed to publish:', error);
    alert('发布失败: ' + (error.response?.data?.message || error.message));
  }
};

watch(() => currentTheme.id, () => {
  loadVersions();
});
</script>
