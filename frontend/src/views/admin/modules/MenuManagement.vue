<template>
  <div class="space-y-6">
    <!-- 页面标题 -->
    <div class="flex flex-col sm:flex-row sm:justify-between sm:items-center gap-4">
      <h2 class="text-3xl font-bold text-content">菜单管理</h2>
      <button
        @click="showAddModal = true"
        class="inline-flex items-center gap-2 px-6 py-3 bg-primary text-white rounded-xl hover:bg-primary-dark transition-all duration-200 shadow-lg hover:shadow-xl"
      >
        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/>
        </svg>
        新增菜单项
      </button>
    </div>

    <!-- 菜单列表 -->
    <div class="bg-container rounded-2xl shadow-md overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full">
          <thead class="bg-surface border-b border-divider">
            <tr>
              <th class="px-4 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider w-12">
                <svg class="w-5 h-5 inline-block text-muted" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 16V4m0 0L3 8m4-4l4 4m6 0v12m0 0l4-4m-4 4l-4-4"/>
                </svg>
              </th>
              <th class="px-2 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider w-12"></th>
              <th class="px-4 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">排序</th>
              <th class="px-4 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">标题</th>
              <th class="px-4 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">链接</th>
              <th class="px-4 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">图标</th>
              <th class="px-4 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">是否外链</th>
              <th class="px-4 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">状态</th>
              <th class="px-4 py-4 text-left text-xs font-semibold text-content uppercase tracking-wider">操作</th>
            </tr>
          </thead>
          <tbody ref="menuTableBody" class="divide-y divide-divider">
            <template v-for="menu in menus" :key="menu.id">
              <!-- 父级菜单行 -->
              <tr 
                :data-id="menu.id"
                :data-parent-id="menu.parent_id || ''"
                class="menu-row hover:bg-surface transition-colors duration-150 cursor-move group"
              >
                <!-- 拖拽手柄图标 -->
                <td class="px-4 py-4 whitespace-nowrap drag-handle cursor-move">
                  <svg class="w-5 h-5 text-muted group-hover:text-content transition-colors" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M9 3h2v2H9V3zm0 4h2v2H9V7zm0 4h2v2H9v-2zm0 4h2v2H9v-2zm0 4h2v2H9v-2zm4-16h2v2h-2V3zm0 4h2v2h-2V7zm0 4h2v2h-2v-2zm0 4h2v2h-2v-2zm0 4h2v2h-2v-2z"/>
                  </svg>
                </td>
                <!-- 展开/收起图标 -->
                <td class="px-2 py-4 whitespace-nowrap">
                  <button 
                    v-if="menu.children && menu.children.length > 0"
                    @click="toggleExpand(menu.id)"
                    class="text-muted hover:text-content transition-colors"
                  >
                    <svg class="w-5 h-5 transition-transform duration-200" :class="{'rotate-90': expandedMenus.includes(menu.id)}" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/>
                    </svg>
                  </button>
                  <div v-else class="w-5 h-5"></div>
                </td>
                <td class="px-4 py-4 whitespace-nowrap">
                  <span class="text-sm font-semibold text-primary">{{ menu.sort_order }}</span>
                </td>
                <td class="px-4 py-4 whitespace-nowrap">
                  <div class="font-medium text-content">{{ menu.title }}</div>
                </td>
                <td class="px-4 py-4">
                  <div class="text-sm text-content max-w-xs truncate">{{ menu.url }}</div>
                </td>
                <td class="px-4 py-4 whitespace-nowrap">
                  <div v-if="menu.icon" class="flex items-center gap-2">
                    <svg class="w-5 h-5 text-muted" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" :d="menu.icon"/>
                    </svg>
                    <span class="text-xs text-muted">已设置</span>
                  </div>
                  <span v-else class="text-xs text-muted">无图标</span>
                </td>
                <td class="px-4 py-4 whitespace-nowrap">
                  <span :class="['px-3 py-1 text-xs font-medium rounded-full', menu.is_external ? 'bg-surface-info text-highlight-info' : 'bg-surface-neutral text-muted']">
                    {{ menu.is_external ? '外链' : '内部' }}
                  </span>
                </td>
                <td class="px-4 py-4 whitespace-nowrap">
                  <span :class="['px-3 py-1 text-xs font-medium rounded-full', menu.is_active ? 'bg-surface-success text-highlight-success' : 'bg-surface-neutral text-muted']">
                    {{ menu.is_active ? '已启用' : '已禁用' }}
                  </span>
                </td>
                <td class="px-4 py-4 whitespace-nowrap text-sm">
                  <div class="flex items-center gap-2">
                    <button
                      @click="toggleMenuStatus(menu)"
                      :class="['transition-colors duration-150', menu.is_active ? 'text-warning hover:text-warning-dark' : 'text-success hover:text-success-dark']"
                      :title="menu.is_active ? '禁用' : '启用'"
                    >
                      <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path v-if="menu.is_active" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M18.364 18.364A9 9 0 005.636 5.636m12.728 12.728A9 9 0 015.636 5.636m12.728 12.728L5.636 5.636"/>
                        <path v-else stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/>
                      </svg>
                    </button>
                    <button
                      @click="editMenu(menu)"
                      class="text-primary hover:text-primary-dark transition-colors duration-150"
                      title="编辑"
                    >
                      <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"/>
                      </svg>
                    </button>
                    <button
                      @click="confirmDeleteMenu(menu)"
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
              
              <!-- 子级菜单行 -->
              <template v-if="expandedMenus.includes(menu.id) && menu.children && menu.children.length > 0">
                <tr 
                  v-for="child in menu.children" 
                  :key="child.id"
                  :data-id="child.id"
                  :data-parent-id="child.parent_id"
                  class="menu-row bg-surface hover:bg-gray-100 transition-colors duration-150 cursor-move group"
                >
                  <!-- 拖拽手柄图标 -->
                  <td class="px-4 py-4 whitespace-nowrap drag-handle cursor-move">
                    <svg class="w-5 h-5 text-muted group-hover:text-content transition-colors ml-4" fill="currentColor" viewBox="0 0 24 24">
                      <path d="M9 3h2v2H9V3zm0 4h2v2H9V7zm0 4h2v2H9v-2zm0 4h2v2H9v-2zm0 4h2v2H9v-2zm4-16h2v2h-2V3zm0 4h2v2h-2V7zm0 4h2v2h-2v-2zm0 4h2v2h-2v-2zm0 4h2v2h-2v-2z"/>
                    </svg>
                  </td>
                  <!-- 子菜单箭头图标 -->
                  <td class="px-2 py-4 whitespace-nowrap">
                    <div class="ml-2 text-muted">
                      <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/>
                      </svg>
                    </div>
                  </td>
                  <td class="px-4 py-4 whitespace-nowrap">
                    <span class="text-sm font-semibold text-primary">{{ child.sort_order }}</span>
                  </td>
                  <td class="px-4 py-4 whitespace-nowrap">
                    <div class="font-medium text-content pl-4">{{ child.title }}</div>
                  </td>
                  <td class="px-4 py-4">
                    <div class="text-sm text-content max-w-xs truncate">{{ child.url }}</div>
                  </td>
                  <td class="px-4 py-4 whitespace-nowrap">
                    <div v-if="child.icon" class="flex items-center gap-2">
                      <svg class="w-5 h-5 text-muted" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" :d="child.icon"/>
                      </svg>
                      <span class="text-xs text-muted">已设置</span>
                    </div>
                    <span v-else class="text-xs text-muted">无图标</span>
                  </td>
                  <td class="px-4 py-4 whitespace-nowrap">
                    <span :class="['px-3 py-1 text-xs font-medium rounded-full', child.is_external ? 'bg-surface-info text-highlight-info' : 'bg-surface-neutral text-muted']">
                      {{ child.is_external ? '外链' : '内部' }}
                    </span>
                  </td>
                  <td class="px-4 py-4 whitespace-nowrap">
                    <span :class="['px-3 py-1 text-xs font-medium rounded-full', child.is_active ? 'bg-surface-success text-highlight-success' : 'bg-surface-neutral text-muted']">
                      {{ child.is_active ? '已启用' : '已禁用' }}
                    </span>
                  </td>
                  <td class="px-4 py-4 whitespace-nowrap text-sm">
                    <div class="flex items-center gap-2">
                      <button
                        @click="toggleMenuStatus(child)"
                        :class="['transition-colors duration-150', child.is_active ? 'text-warning hover:text-warning-dark' : 'text-success hover:text-success-dark']"
                        :title="child.is_active ? '禁用' : '启用'"
                      >
                        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                          <path v-if="child.is_active" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M18.364 18.364A9 9 0 005.636 5.636m12.728 12.728A9 9 0 015.636 5.636m12.728 12.728L5.636 5.636"/>
                          <path v-else stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/>
                        </svg>
                      </button>
                      <button
                        @click="editMenu(child)"
                        class="text-primary hover:text-primary-dark transition-colors duration-150"
                        title="编辑"
                      >
                        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"/>
                        </svg>
                      </button>
                      <button
                        @click="confirmDeleteMenu(child)"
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
              </template>
            </template>
            
            <tr v-if="menus.length === 0">
              <td colspan="9" class="px-6 py-12 text-center text-muted">
                <svg class="w-16 h-16 mx-auto mb-4 text-muted opacity-50" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/>
                </svg>
                <p class="text-lg">暂无菜单数据</p>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- 新增/编辑菜单模态框 -->
    <div v-if="showAddModal || showEditModal" class="fixed inset-0 bg-black bg-opacity-50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="bg-container rounded-2xl shadow-2xl max-w-2xl w-full">
        <div class="border-b border-divider px-6 py-4 flex justify-between items-center">
          <h3 class="text-2xl font-bold text-content">{{ showEditModal ? '编辑菜单' : '新增菜单' }}</h3>
          <button @click="closeModal" class="text-muted hover:text-content transition-colors">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <div class="p-6 space-y-6">
          <!-- 标题 -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">菜单标题 *</label>
            <input
              v-model="menuForm.title"
              type="text"
              placeholder="请输入菜单标题"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
            />
          </div>

          <!-- 链接 -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">菜单链接 *</label>
            <div class="flex gap-2">
              <input
                v-model="menuForm.url"
                type="text"
                placeholder="请输入菜单链接（如：/products 或 https://example.com）"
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
            <input
              v-model="menuForm.icon"
              type="text"
              placeholder="SVG path 数据（可选）"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
            />
            <p class="mt-1 text-xs text-muted">示例：M4 6h16M4 12h16M4 18h16</p>
          </div>

          <!-- 父菜单选择 -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">父菜单</label>
            <select
              v-model="menuForm.parent_id"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
            >
              <option :value="null">无（作为顶级菜单）</option>
              <option 
                v-for="menu in allMenus" 
                :key="menu.id" 
                :value="menu.id"
                :disabled="editingId === menu.id"
              >
                {{ menu.title }}
              </option>
            </select>
            <p class="mt-1 text-xs text-muted">选择父菜单后，该菜单将成为二级菜单</p>
          </div>

          <!-- 排序、外链、状态 -->
          <div class="grid grid-cols-3 gap-4">
            <div>
              <label class="block text-sm font-medium text-content mb-2">排序</label>
              <input
                v-model.number="menuForm.sort_order"
                type="number"
                min="0"
                placeholder="数值越小越靠前"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
              />
            </div>
            <div>
              <label class="block text-sm font-medium text-content mb-2">是否外链</label>
              <select
                v-model="menuForm.is_external"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
              >
                <option :value="false">否</option>
                <option :value="true">是</option>
              </select>
            </div>
            <div>
              <label class="block text-sm font-medium text-content mb-2">状态</label>
              <select
                v-model="menuForm.is_active"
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
            @click="saveMenu"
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
import { ref, onMounted, nextTick } from 'vue';
import { apiService } from '../../../services/api';
import Sortable from 'sortablejs';

export default {
  name: 'MenuManagement',
  emits: ['show-message', 'confirm'],
  setup(props, { emit }) {
    const menus = ref([]);
    const allMenus = ref([]); // 所有菜单，用于父菜单选择
    const showAddModal = ref(false);
    const showEditModal = ref(false);
    const menuForm = ref({
      title: '',
      url: '',
      icon: '',
      sort_order: 0,
      is_external: false,
      is_active: true,
      parent_id: null  // 添加父菜单ID
    });
    const editingId = ref(null);
    const expandedMenus = ref([]); // 展开的菜单ID列表
    const menuTableBody = ref(null); // 表格 body 元素引用
    let sortable = null; // Sortable 实例
    
    // 页面选择器相关状态
    const showPageSelector = ref(false);
    const customPages = ref([]);
    const pageSearch = ref('');
    const loadingPages = ref(false);
    let searchTimeout = null;

    // 获取菜单列表
    const fetchMenus = async () => {
      try {
        const data = await apiService.getMenus();
        allMenus.value = data.menus || [];
        menus.value = data.menus || [];
        // 重新初始化拖拽功能
        await nextTick();
        initSortable();
      } catch (error) {
        console.error('获取菜单列表失败:', error);
        emit('show-message', '获取菜单列表失败', 'error');
      }
    };

    // 切换展开/收起子菜单
    const toggleExpand = (menuId) => {
      const index = expandedMenus.value.indexOf(menuId);
      if (index > -1) {
        expandedMenus.value.splice(index, 1);
      } else {
        expandedMenus.value.push(menuId);
      }
      // 重新初始化拖拽（因为 DOM 发生了变化）
      nextTick(() => {
        initSortable();
      });
    };

    // 初始化拖拽功能
    const initSortable = () => {
      if (sortable) {
        sortable.destroy();
      }
      
      if (!menuTableBody.value) return;
      
      sortable = new Sortable(menuTableBody.value, {
        animation: 150,
        handle: '.drag-handle', // 只能通过拖拽手柄进行拖拽
        draggable: '.menu-row',
        ghostClass: 'sortable-ghost',
        chosenClass: 'sortable-chosen',
        dragClass: 'sortable-drag',
        onEnd: async (evt) => {
          // 拖拽结束，保存新顺序
          await saveOrder();
        }
      });
    };

    // 保存排序
    const saveOrder = async () => {
      try {
        // 收集所有菜单项的新顺序
        const rows = menuTableBody.value.querySelectorAll('.menu-row');
        const items = [];
        
        rows.forEach((row, index) => {
          const id = parseInt(row.dataset.id);
          const parentId = row.dataset.parentId ? parseInt(row.dataset.parentId) : null;
          items.push({
            id,
            sort_order: index,
            parent_id: parentId
          });
        });
        
        await apiService.reorderMenus(items);
        emit('show-message', '菜单顺序已保存', 'success');
        // 重新获取菜单列表
        await fetchMenus();
      } catch (error) {
        console.error('保存菜单顺序失败:', error);
        emit('show-message', '保存菜单顺序失败', 'error');
      }
    };

    // 编辑菜单
    const editMenu = (menu) => {
      editingId.value = menu.id;
      menuForm.value = {
        title: menu.title,
        url: menu.url,
        icon: menu.icon || '',
        sort_order: menu.sort_order || 0,
        is_external: menu.is_external || false,
        is_active: menu.is_active,
        parent_id: menu.parent_id || null
      };
      showEditModal.value = true;
    };

    // 保存菜单
    const saveMenu = async () => {
      if (!menuForm.value.title.trim()) {
        emit('show-message', '请输入菜单标题', 'error');
        return;
      }
      if (!menuForm.value.url.trim()) {
        emit('show-message', '请输入菜单链接', 'error');
        return;
      }

      try {
        if (showEditModal.value) {
          await apiService.updateMenu(editingId.value, menuForm.value);
          emit('show-message', '菜单更新成功', 'success');
        } else {
          await apiService.createMenu(menuForm.value);
          emit('show-message', '菜单创建成功', 'success');
        }
        closeModal();
        fetchMenus();
      } catch (error) {
        console.error('保存菜单失败:', error);
        emit('show-message', '保存菜单失败', 'error');
      }
    };

    // 切换菜单状态
    const toggleMenuStatus = async (menu) => {
      try {
        await apiService.updateMenu(menu.id, { is_active: !menu.is_active });
        emit('show-message', `菜单已${menu.is_active ? '禁用' : '启用'}`, 'success');
        fetchMenus();
      } catch (error) {
        console.error('更新菜单状态失败:', error);
        emit('show-message', '更新菜单状态失败', 'error');
      }
    };

    // 确认删除菜单
    const confirmDeleteMenu = (menu) => {
      emit('confirm', `确定要删除菜单"${menu.title}"吗？`, async () => {
        try {
          await apiService.deleteMenu(menu.id);
          emit('show-message', '菜单删除成功', 'success');
          fetchMenus();
        } catch (error) {
          console.error('删除菜单失败:', error);
          emit('show-message', '删除菜单失败', 'error');
        }
      });
    };

    // 关闭模态框
    const closeModal = () => {
      showAddModal.value = false;
      showEditModal.value = false;
      menuForm.value = {
        title: '',
        url: '',
        icon: '',
        sort_order: 0,
        is_external: false,
        is_active: true,
        parent_id: null
      };
      editingId.value = null;
    };

    // 获取自定义页面列表
    const fetchCustomPages = async () => {
      loadingPages.value = true;
      try {
        const params = {
          show_all: true, // 获取所有页面（包括禁用的）
          per_page: 100 // 获取更多页面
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
      menuForm.value.url = `/pages/${page.slug}`;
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
      fetchMenus();
    });

    return {
      menus,
      allMenus,
      showAddModal,
      showEditModal,
      menuForm,
      expandedMenus,
      menuTableBody,
      showPageSelector,
      customPages,
      pageSearch,
      loadingPages,
      fetchMenus,
      editMenu,
      saveMenu,
      toggleMenuStatus,
      confirmDeleteMenu,
      closeModal,
      toggleExpand,
      searchPages,
      selectPage,
      openPageSelector,
      closePageSelector
    };
  }
};
</script>

<style scoped>
/* 拖拽相关样式 */
.sortable-ghost {
  opacity: 0.4;
  background: #f0f9ff;
}

.sortable-chosen {
  background: #e0f2fe;
}

.sortable-drag {
  opacity: 1;
  background: #ffffff;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
}

.menu-row {
  position: relative;
}

.drag-handle {
  cursor: grab;
  user-select: none;
}

.drag-handle:active {
  cursor: grabbing;
}

/* 拖拽手柄 hover 效果 */
.drag-handle:hover svg {
  transform: scale(1.1);
}
</style>
