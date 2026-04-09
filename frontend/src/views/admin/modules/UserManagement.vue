<template>
  <div>
    <h2 class="text-2xl font-bold mb-6 text-title">用户管理</h2>
    
    <!-- 搜索栏和操作按钮 -->
    <div class="flex justify-between items-center mb-4">
      <input 
        type="text" 
        v-model="searchQuery"
        placeholder="搜索用户名或邮箱" 
        class="px-3 py-2 border border-medium bg-input-bg text-title rounded-md focus:outline-none focus:ring-2 focus:ring-primary w-64"
        @input="handleSearch"
      >
      <button
        @click="openCreateModal"
        class="px-4 py-2.5 bg-primary text-white rounded-lg hover:bg-primary-dark transition-all duration-200 flex items-center gap-2"
      >
        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/>
        </svg>
        新增用户
      </button>
    </div>
    
    <!-- 用户列表 -->
    <div class="bg-container rounded-lg shadow overflow-hidden">
      <table class="min-w-full divide-y divide-border-light">
        <thead class="bg-table-header">
          <tr>
            <th class="px-6 py-3 text-left text-xs font-medium text-muted uppercase tracking-wider">用户名</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-muted uppercase tracking-wider">邮箱</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-muted uppercase tracking-wider">电话</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-muted uppercase tracking-wider">角色</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-muted uppercase tracking-wider">注册时间</th>
            <th class="px-6 py-3 text-right text-xs font-medium text-muted uppercase tracking-wider">操作</th>
          </tr>
        </thead>
        <tbody class="bg-container divide-y divide-border-light">
          <tr v-for="user in users" :key="user.id" class="hover:bg-secondary-light transition-colors">
            <td class="px-6 py-4 whitespace-nowrap">
              <div class="flex items-center">
                <div class="flex-shrink-0 h-10 w-10 bg-primary text-white rounded-full flex items-center justify-center font-bold">
                  {{ user.username?.charAt(0).toUpperCase() }}
                </div>
                <div class="ml-4">
                  <div class="text-sm font-medium text-title">{{ user.username }}</div>
                </div>
              </div>
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-muted">
              {{ user.email }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-muted">
              {{ user.phone || '-' }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap">
              <span :class="['px-2 inline-flex text-xs leading-5 font-semibold rounded-full', 
                user.is_admin ? 'bg-surface-error text-highlight-error' : 'bg-surface-info text-highlight-info']">
                {{ user.is_admin ? '管理员' : '普通用户' }}
              </span>
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-muted">
              {{ formatDate(user.created_at) }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-right text-sm font-medium">
              <div class="flex items-center justify-end gap-2">
                <button 
                  class="text-primary hover:text-primary-dark transition-colors"
                  @click="viewUser(user)"
                  title="查看详情"
                >
                  <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/>
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"/>
                  </svg>
                </button>
                <button 
                  class="text-info hover:text-info-dark transition-colors"
                  @click="editUser(user)"
                  title="编辑"
                >
                  <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"/>
                  </svg>
                </button>
                <button 
                  class="text-error hover:text-error-hover" 
                  @click="confirmDeleteUser(user)"
                  :disabled="user.is_admin"
                  :class="{ 'opacity-50 cursor-not-allowed': user.is_admin }"
                  title="删除"
                >
                  <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"/>
                  </svg>
                </button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
      <div v-if="users.length === 0" class="text-center py-12 text-muted">
        暂无用户数据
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
    
    <!-- 新增/编辑用户模态框 -->
    <div v-if="showModal" class="fixed inset-0 bg-black bg-opacity-50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="bg-container rounded-2xl shadow-2xl max-w-2xl w-full max-h-[90vh] overflow-y-auto">
        <div class="sticky top-0 bg-container border-b border-divider px-6 py-4 flex justify-between items-center">
          <h3 class="text-2xl font-bold text-content">{{ isEditing ? '编辑用户' : '新增用户' }}</h3>
          <button @click="closeModal" class="text-muted hover:text-content transition-colors">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <form @submit.prevent="saveUser" class="p-6 space-y-4">
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <!-- 用户名 -->
            <div>
              <label class="block text-sm font-medium text-content mb-2">用户名 *</label>
              <input
                v-model="userForm.username"
                type="text"
                required
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
                placeholder="请输入用户名"
              />
            </div>

            <!-- 邮箱 -->
            <div>
              <label class="block text-sm font-medium text-content mb-2">邮箱 *</label>
              <input
                v-model="userForm.email"
                type="email"
                required
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
                placeholder="请输入邮箱"
              />
            </div>

            <!-- 密码 -->
            <div>
              <label class="block text-sm font-medium text-content mb-2">
                密码 {{ isEditing ? '(留空不修改)' : '*' }}
              </label>
              <input
                v-model="userForm.password"
                type="password"
                :required="!isEditing"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
                placeholder="请输入密码"
              />
            </div>

            <!-- 姓名 -->
            <div>
              <label class="block text-sm font-medium text-content mb-2">姓名</label>
              <input
                v-model="userForm.full_name"
                type="text"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
                placeholder="请输入姓名"
              />
            </div>

            <!-- 电话 -->
            <div>
              <label class="block text-sm font-medium text-content mb-2">电话</label>
              <input
                v-model="userForm.phone"
                type="tel"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
                placeholder="请输入电话"
              />
            </div>

            <!-- 管理员权限 -->
            <div>
              <label class="block text-sm font-medium text-content mb-2">角色</label>
              <select
                v-model="userForm.is_admin"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
              >
                <option :value="false">普通用户</option>
                <option :value="true">管理员</option>
              </select>
            </div>
          </div>

          <!-- 地址 -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">地址</label>
            <textarea
              v-model="userForm.address"
              rows="3"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
              placeholder="请输入地址"
            ></textarea>
          </div>

          <div class="flex justify-end gap-3 pt-4 border-t border-divider">
            <button
              type="button"
              @click="closeModal"
              class="px-6 py-2.5 bg-surface text-content border border-divider rounded-lg hover:bg-muted transition-all duration-200"
            >
              取消
            </button>
            <button
              type="submit"
              class="px-6 py-2.5 bg-primary text-white rounded-lg hover:bg-primary-dark transition-all duration-200"
            >
              保存
            </button>
          </div>
        </form>
      </div>
    </div>

    <!-- 查看用户详情模态框 -->
    <div v-if="showViewModal" class="fixed inset-0 bg-black bg-opacity-50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="bg-container rounded-2xl shadow-2xl max-w-2xl w-full max-h-[90vh] overflow-y-auto">
        <div class="sticky top-0 bg-container border-b border-divider px-6 py-4 flex justify-between items-center">
          <h3 class="text-2xl font-bold text-content">用户详情</h3>
          <button @click="showViewModal = false" class="text-muted hover:text-content transition-colors">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <div v-if="selectedUser" class="p-6 space-y-4">
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <span class="text-sm text-muted">用户名：</span>
              <span class="text-sm text-content font-medium ml-2">{{ selectedUser.username }}</span>
            </div>
            <div>
              <span class="text-sm text-muted">邮箱：</span>
              <span class="text-sm text-content ml-2">{{ selectedUser.email }}</span>
            </div>
            <div>
              <span class="text-sm text-muted">姓名：</span>
              <span class="text-sm text-content ml-2">{{ selectedUser.full_name || '-' }}</span>
            </div>
            <div>
              <span class="text-sm text-muted">电话：</span>
              <span class="text-sm text-content ml-2">{{ selectedUser.phone || '-' }}</span>
            </div>
            <div>
              <span class="text-sm text-muted">角色：</span>
              <span :class="['px-2 py-1 text-xs rounded-full ml-2', 
                selectedUser.is_admin ? 'bg-surface-error text-highlight-error' : 'bg-surface-info text-highlight-info']">
                {{ selectedUser.is_admin ? '管理员' : '普通用户' }}
              </span>
            </div>
            <div>
              <span class="text-sm text-muted">注册时间：</span>
              <span class="text-sm text-content ml-2">{{ formatDate(selectedUser.created_at) }}</span>
            </div>
          </div>
          <div>
            <span class="text-sm text-muted block mb-1">地址：</span>
            <div class="text-sm text-content bg-surface p-3 rounded-lg">
              {{ selectedUser.address || '未填写' }}
            </div>
          </div>
        </div>

        <div class="border-t border-divider px-6 py-4 flex justify-end">
          <button
            @click="showViewModal = false"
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
import Pagination from '../../../components/Pagination.vue';
import { formatDate, debounce } from '../../../utils/adminHelpers';

export default {
  name: 'UserManagement',
  components: {
    Pagination
  },
  emits: ['show-message', 'confirm'],
  setup(props, { emit }) {
    const users = ref([]);
    const searchQuery = ref('');
    const pagination = ref({
      currentPage: 1,
      totalPages: 1,
      total: 0,
      perPage: 10
    });

    // 模态框状态
    const showModal = ref(false);
    const showViewModal = ref(false);
    const isEditing = ref(false);
    const editingUserId = ref(null);
    const selectedUser = ref(null);

    // 用户表单
    const userForm = ref({
      username: '',
      email: '',
      password: '',
      full_name: '',
      phone: '',
      address: '',
      is_admin: false
    });

    const fetchUsers = async () => {
      try {
        const params = {
          page: pagination.value.currentPage,
          per_page: pagination.value.perPage,
          search: searchQuery.value
        };
        const data = await apiService.getAllUsers(params);
        users.value = data.users || [];
        pagination.value.total = data.total;
        pagination.value.totalPages = data.pages;
      } catch (error) {
        console.error('获取用户失败:', error);
        emit('show-message', '获取用户失败', 'error');
      }
    };

    const handleSearch = debounce(() => {
      pagination.value.currentPage = 1;
      fetchUsers();
    }, 300);

    const handlePageChange = (page) => {
      pagination.value.currentPage = page;
      fetchUsers();
    };

    const handlePerPageChange = (perPage) => {
      pagination.value.perPage = perPage;
      pagination.value.currentPage = 1;
      fetchUsers();
    };

    // 打开新增模态框
    const openCreateModal = () => {
      isEditing.value = false;
      editingUserId.value = null;
      userForm.value = {
        username: '',
        email: '',
        password: '',
        full_name: '',
        phone: '',
        address: '',
        is_admin: false
      };
      showModal.value = true;
    };

    // 查看用户详情
    const viewUser = (user) => {
      selectedUser.value = user;
      showViewModal.value = true;
    };

    // 编辑用户
    const editUser = (user) => {
      isEditing.value = true;
      editingUserId.value = user.id;
      userForm.value = {
        username: user.username,
        email: user.email,
        password: '', // 密码不显示
        full_name: user.full_name || '',
        phone: user.phone || '',
        address: user.address || '',
        is_admin: user.is_admin
      };
      showModal.value = true;
    };

    // 保存用户
    const saveUser = async () => {
      try {
        const data = {
          username: userForm.value.username,
          email: userForm.value.email,
          full_name: userForm.value.full_name,
          phone: userForm.value.phone,
          address: userForm.value.address,
          is_admin: userForm.value.is_admin
        };

        // 如果有密码，才添加到数据中
        if (userForm.value.password) {
          data.password = userForm.value.password;
        }

        if (isEditing.value) {
          await apiService.updateUser(editingUserId.value, data);
          emit('show-message', '用户更新成功', 'success');
        } else {
          await apiService.createUser(data);
          emit('show-message', '用户创建成功', 'success');
        }

        closeModal();
        fetchUsers();
      } catch (error) {
        console.error('保存用户失败:', error);
        const errorMsg = error.response?.data?.message || '保存用户失败';
        emit('show-message', errorMsg, 'error');
      }
    };

    // 关闭模态框
    const closeModal = () => {
      showModal.value = false;
      isEditing.value = false;
      editingUserId.value = null;
      userForm.value = {
        username: '',
        email: '',
        password: '',
        full_name: '',
        phone: '',
        address: '',
        is_admin: false
      };
    };

    // 确认删除用户
    const confirmDeleteUser = (user) => {
      if (user.is_admin) {
        emit('show-message', '不能删除管理员账户', 'error');
        return;
      }
      
      emit('confirm', {
        message: `确定要删除用户 "${user.username}" 吗？此操作不可恢复。`,
        onConfirm: () => deleteUser(user.id)
      });
    };

    const deleteUser = async (userId) => {
      try {
        await apiService.deleteUser(userId);
        emit('show-message', '用户删除成功', 'success');
        fetchUsers();
      } catch (error) {
        console.error('删除用户失败:', error);
        emit('show-message', error.response?.data?.message || '删除用户失败', 'error');
      }
    };

    onMounted(() => {
      fetchUsers();
    });

    return {
      users,
      searchQuery,
      pagination,
      showModal,
      showViewModal,
      isEditing,
      selectedUser,
      userForm,
      fetchUsers,
      handleSearch,
      handlePageChange,
      handlePerPageChange,
      openCreateModal,
      viewUser,
      editUser,
      saveUser,
      closeModal,
      confirmDeleteUser,
      deleteUser,
      formatDate
    };
  }
};
</script>
