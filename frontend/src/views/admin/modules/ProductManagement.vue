<template>
  <div>
    <h2 class="text-2xl font-bold mb-6 text-title">商品管理</h2>
    
    <!-- 搜索和筛选 -->
    <div class="flex justify-between items-center mb-4">
      <div class="flex items-center space-x-4">
        <input 
          type="text" 
          v-model="searchQuery"
          placeholder="搜索商品名称" 
          class="px-3 py-2 border border-medium bg-input-bg text-title rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
          @input="handleSearch"
        >
        <select 
          v-model="categoryFilter"
          class="px-3 py-2 border border-medium bg-input-bg text-title rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
          @change="fetchData"
        >
          <option value="">全部分类</option>
          <option v-for="category in categories" :key="category.id" :value="category.id">
            {{ category.name }}
          </option>
        </select>
      </div>
      <button class="btn btn-primary" @click="showAddModal = true">
        新增商品
      </button>
    </div>
    
    <!-- 商品列表 -->
    <div class="bg-container rounded-lg shadow overflow-hidden">
      <table class="min-w-full divide-y divide-border-light">
        <thead class="bg-table-header">
          <tr>
            <th class="px-6 py-3 text-left text-xs font-medium text-muted uppercase tracking-wider">商品信息</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-muted uppercase tracking-wider">分类</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-muted uppercase tracking-wider">价格</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-muted uppercase tracking-wider">库存</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-muted uppercase tracking-wider">状态</th>
            <th class="px-6 py-3 text-right text-xs font-medium text-muted uppercase tracking-wider">操作</th>
          </tr>
        </thead>
        <tbody class="bg-container divide-y divide-border-light">
          <tr v-for="product in products" :key="product.id" class="hover:bg-secondary-light transition-colors">
            <td class="px-6 py-4">
              <div class="flex items-center">
                <div class="flex-shrink-0 h-12 w-12 bg-secondary-light rounded-md overflow-hidden border border-border-light">
                  <img v-if="product.images && product.images.length > 0" :src="product.images[0]" :alt="product.name" class="h-full w-full object-cover">
                  <div v-else class="h-full w-full flex items-center justify-center text-muted text-xs">无图</div>
                </div>
                <div class="ml-4">
                  <div class="text-sm font-medium text-title line-clamp-1" :title="product.name">{{ product.name }}</div>
                  <div class="text-xs text-muted">{{ product.brand || '无品牌' }} / {{ product.model || '无型号' }}</div>
                </div>
              </div>
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-muted">
              {{ product.category?.name || '未分类' }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-primary">
              ¥{{ product.price.toFixed(2) }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-muted">
              {{ product.stock }}
            </td>
            <td class="px-6 py-4 whitespace-nowrap">
              <button 
                @click="toggleStatus(product)"
                :class="['px-2 py-1 text-xs font-medium rounded-full transition-colors', 
                  product.is_active ? 'bg-surface-success text-highlight-success hover:bg-success hover:text-white' : 'bg-surface-error text-highlight-error hover:bg-error hover:text-white']"
              >
                {{ product.is_active ? '上架' : '下架' }}
              </button>
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-right text-sm font-medium">
              <button class="text-primary hover:text-primary-active mr-3" @click="edit(product)">编辑</button>
              <button class="text-error hover:text-error-hover" @click="remove(product)">删除</button>
            </td>
          </tr>
        </tbody>
      </table>
      <div v-if="products.length === 0" class="text-center py-12 text-muted">
        暂无商品数据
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

    <!-- 新增/编辑商品模态框 -->
    <div v-if="showAddModal || showEditModal" class="fixed inset-0 bg-black bg-opacity-50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="bg-container rounded-2xl shadow-2xl max-w-4xl w-full max-h-[90vh] overflow-y-auto">
        <div class="border-b border-divider px-6 py-4 flex justify-between items-center sticky top-0 bg-container z-10">
          <h3 class="text-2xl font-bold text-content">{{ showEditModal ? '编辑商品' : '新增商品' }}</h3>
          <button @click="closeModal" class="text-muted hover:text-content transition-colors">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <div class="p-6 space-y-6">
          <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
            <!-- 商品名称 -->
            <div class="md:col-span-2">
              <label class="block text-sm font-medium text-content mb-2">商品名称 *</label>
              <input
                v-model="productForm.name"
                type="text"
                placeholder="请输入商品名称"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
              />
            </div>

            <!-- 分类 -->
            <div>
              <label class="block text-sm font-medium text-content mb-2">分类</label>
              <select
                v-model="productForm.category_id"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
              >
                <option value="">请选择分类</option>
                <option v-for="category in categories" :key="category.id" :value="category.id">
                  {{ category.name }}
                </option>
              </select>
            </div>

            <!-- 价格 -->
            <div>
              <label class="block text-sm font-medium text-content mb-2">价格 *</label>
              <input
                v-model.number="productForm.price"
                type="number"
                step="0.01"
                min="0"
                placeholder="请输入价格"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
              />
            </div>

            <!-- 库存 -->
            <div>
              <label class="block text-sm font-medium text-content mb-2">库存 *</label>
              <input
                v-model.number="productForm.stock"
                type="number"
                min="0"
                placeholder="请输入库存数量"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
              />
            </div>

            <!-- 品牌 -->
            <div>
              <label class="block text-sm font-medium text-content mb-2">品牌</label>
              <input
                v-model="productForm.brand"
                type="text"
                placeholder="请输入品牌"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
              />
            </div>

            <!-- 型号 -->
            <div>
              <label class="block text-sm font-medium text-content mb-2">型号</label>
              <input
                v-model="productForm.model"
                type="text"
                placeholder="请输入型号"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
              />
            </div>

            <!-- 颜色 -->
            <div>
              <label class="block text-sm font-medium text-content mb-2">颜色</label>
              <input
                v-model="productForm.color"
                type="text"
                placeholder="请输入颜色"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
              />
            </div>

            <!-- 状态 -->
            <div>
              <label class="block text-sm font-medium text-content mb-2">状态</label>
              <select
                v-model="productForm.is_active"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
              >
                <option :value="true">上架</option>
                <option :value="false">下架</option>
              </select>
            </div>

            <!-- 商品描述 - 富文本编辑器 -->
            <div class="md:col-span-2">
              <label class="block text-sm font-medium text-content mb-2">商品描述</label>
              <div style="border: 1px solid var(--color-border-medium); border-radius: 8px; overflow: hidden;">
                <Toolbar
                  style="border-bottom: 1px solid var(--color-border-medium);"
                  :editor="editorRef"
                  :defaultConfig="toolbarConfig"
                  mode="default"
                />
                <Editor
                  style="height: 300px; overflow-y: hidden; background-color: var(--color-bg-surface);"
                  v-model="productForm.description"
                  :defaultConfig="editorConfig"
                  mode="default"
                  @onCreated="handleCreated"
                />
              </div>
            </div>

            <!-- 商品图片 -->
            <div class="md:col-span-2">
              <label class="block text-sm font-medium text-content mb-2">商品图片</label>
              
              <!-- 图片预览区 -->
              <div class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 gap-3 mb-3">
                <div 
                  v-for="(image, index) in productImages" 
                  :key="index" 
                  class="relative group aspect-square border-2 border-divider rounded-lg overflow-hidden bg-surface hover:border-primary transition-colors"
                >
                  <img 
                    :src="image" 
                    :alt="`商品图片 ${index + 1}`" 
                    class="w-full h-full object-cover"
                  />
                  <!-- 删除按钮 -->
                  <button
                    @click="removeImage(index)"
                    class="absolute top-1 right-1 bg-error text-white rounded-full p-1 opacity-0 group-hover:opacity-100 transition-opacity hover:bg-error-dark"
                    type="button"
                  >
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
                    </svg>
                  </button>
                  <!-- 主图标记 -->
                  <div 
                    v-if="index === 0" 
                    class="absolute bottom-0 left-0 right-0 bg-primary text-white text-xs text-center py-1"
                  >
                    主图
                  </div>
                </div>
                
                <!-- 上传按钮 -->
                <label class="aspect-square border-2 border-dashed border-divider rounded-lg flex flex-col items-center justify-center cursor-pointer hover:border-primary hover:bg-surface transition-colors group">
                  <svg class="w-8 h-8 text-muted group-hover:text-primary transition-colors" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/>
                  </svg>
                  <span class="text-xs text-muted mt-2 group-hover:text-primary transition-colors">上传图片</span>
                  <input 
                    type="file" 
                    accept="image/*" 
                    multiple
                    @change="handleImageUpload" 
                    class="hidden"
                  />
                </label>
              </div>
              
              <!-- URL添加 -->
              <div class="flex gap-2">
                <input
                  v-model="imageUrlInput"
                  type="text"
                  placeholder="或者输入图片URL后点击添加"
                  class="flex-1 px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
                  @keyup.enter="addImageByUrl"
                />
                <button
                  @click="addImageByUrl"
                  type="button"
                  class="px-4 py-2.5 bg-primary text-white rounded-lg hover:bg-primary-dark transition-colors"
                >
                  添加URL
                </button>
              </div>
              
              <p class="text-xs text-muted mt-2">
                支持上传多张图片，第一张作为主图。支持 JPG、PNG、GIF 格式。
              </p>
            </div>

            <!-- 特性 -->
            <div class="md:col-span-2">
              <label class="block text-sm font-medium text-content mb-2">商品特性（每行一个）</label>
              <textarea
                v-model="featuresText"
                rows="3"
                placeholder="请输入商品特性，每行一个特性"
                class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200 resize-none"
              ></textarea>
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
            @click="saveProduct"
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
import { ref, onMounted, computed, shallowRef, onBeforeUnmount } from 'vue';
import { apiService } from '../../../services/api';
import Pagination from '../../../components/Pagination.vue';
import { debounce } from '../../../utils/adminHelpers';
import { Editor, Toolbar } from '@wangeditor/editor-for-vue';
import '@wangeditor/editor/dist/css/style.css';

export default {
  name: 'ProductManagement',
  components: {
    Pagination,
    Editor,
    Toolbar
  },
  emits: ['show-message', 'confirm'],
  setup(props, { emit }) {
    const products = ref([]);
    const categories = ref([]);
    const searchQuery = ref('');
    const categoryFilter = ref('');
    const showAddModal = ref(false);
    const showEditModal = ref(false);
    const editingId = ref(null);
    const pagination = ref({
      currentPage: 1,
      totalPages: 1,
      total: 0,
      perPage: 10
    });

    // 商品表单
    const productForm = ref({
      name: '',
      description: '',
      price: 0,
      stock: 0,
      category_id: '',
      brand: '',
      model: '',
      color: '',
      is_active: true
    });

    // 图片和特性的文本输入
    const imagesText = ref('');
    const featuresText = ref('');
    
    // 图片管理
    const productImages = ref([]);
    const imageUrlInput = ref('');

    // 富文本编辑器配置
    const editorRef = shallowRef();
    const toolbarConfig = {
      excludeKeys: [
        'group-video' // 排除视频功能
      ]
    };
    const editorConfig = {
      placeholder: '请输入商品描述，支持图片、样式等...',
      MENU_CONF: {
        uploadImage: {
          async customUpload(file, insertFn) {
            try {
              const result = await apiService.uploadFile(file);
              // 插入图片到编辑器
              insertFn(result.url, file.name, result.url);
            } catch (error) {
              console.error('图片上传失败:', error);
              emit('show-message', '图片上传失败', 'error');
            }
          }
        }
      }
    };

    const handleCreated = (editor) => {
      editorRef.value = editor;
    };

    // 图片上传处理
    const handleImageUpload = async (event) => {
      const files = Array.from(event.target.files);
      if (files.length === 0) return;

      for (const file of files) {
        // 验证文件类型
        if (!file.type.startsWith('image/')) {
          emit('show-message', `${file.name} 不是图片文件`, 'error');
          continue;
        }

        // 验证文件大小（最大5MB）
        if (file.size > 5 * 1024 * 1024) {
          emit('show-message', `${file.name} 超过5MB，请压缩后上传`, 'error');
          continue;
        }

        try {
          const result = await apiService.uploadFile(file);
          productImages.value.push(result.url);
        } catch (error) {
          console.error(`${file.name} 上传失败:`, error);
          emit('show-message', `${file.name} 上传失败`, 'error');
        }
      }

      // 清空输入，允许重复上传同一文件
      event.target.value = '';
    };

    // 通过URL添加图片
    const addImageByUrl = () => {
      const url = imageUrlInput.value.trim();
      if (!url) {
        emit('show-message', '请输入图片URL', 'error');
        return;
      }

      // 简单验证URL格式
      if (!url.match(/\.(jpg|jpeg|png|gif|webp)(\?.*)?$/i) && !url.startsWith('/uploads/') && !url.startsWith('http')) {
        emit('show-message', '请输入有效的图片URL', 'error');
        return;
      }

      productImages.value.push(url);
      imageUrlInput.value = '';
    };

    // 删除图片
    const removeImage = (index) => {
      productImages.value.splice(index, 1);
    };

    const fetchData = async () => {
      try {
        const params = {
          page: pagination.value.currentPage,
          per_page: pagination.value.perPage,
          search: searchQuery.value,
          category_id: categoryFilter.value,
          show_all: true  // 管理员查看所有商品
        };
        const data = await apiService.getProducts(params);
        products.value = data.products || [];
        pagination.value.total = data.total;
        pagination.value.totalPages = data.pages;
      } catch (error) {
        console.error('获取商品失败:', error);
        emit('show-message', '获取商品失败', 'error');
      }
    };

    const fetchCategories = async () => {
      try {
        const data = await apiService.getCategories();
        categories.value = data.categories || [];
      } catch (error) {
        console.error('获取分类失败:', error);
      }
    };

    const handleSearch = debounce(() => {
      pagination.value.currentPage = 1;
      fetchData();
    }, 300);

    const handlePageChange = (page) => {
      pagination.value.currentPage = page;
      fetchData();
    };

    const handlePerPageChange = (perPage) => {
      pagination.value.perPage = perPage;
      pagination.value.currentPage = 1;
      fetchData();
    };

    const toggleStatus = async (product) => {
      try {
        await apiService.updateProduct(product.id, {
          is_active: !product.is_active
        });
        product.is_active = !product.is_active;
        emit('show-message', '状态更新成功');
      } catch (error) {
        console.error('更新状态失败:', error);
        emit('show-message', '更新状态失败', 'error');
      }
    };

    // 编辑商品
    const edit = (product) => {
      editingId.value = product.id;
      productForm.value = {
        name: product.name,
        description: product.description || '',
        price: product.price,
        stock: product.stock,
        category_id: product.category_id || '',
        brand: product.brand || '',
        model: product.model || '',
        color: product.color || '',
        is_active: product.is_active
      };
      // 转换数组为文本
      imagesText.value = (product.images || []).join(',');
      featuresText.value = (product.features || []).join('\n');
      // 加载图片到图片管理器
      productImages.value = [...(product.images || [])];
      showEditModal.value = true;
    };

    // 保存商品
    const saveProduct = async () => {
      // 验证必填字段
      if (!productForm.value.name.trim()) {
        emit('show-message', '请输入商品名称', 'error');
        return;
      }
      if (!productForm.value.price || productForm.value.price <= 0) {
        emit('show-message', '请输入正确的价格', 'error');
        return;
      }
      if (productForm.value.stock < 0) {
        emit('show-message', '库存不能为负数', 'error');
        return;
      }

      try {
        // 处理图片和特性
        const formData = {
          ...productForm.value,
          images: productImages.value, // 直接使用图片数组
          features: featuresText.value ? featuresText.value.split('\n').map(f => f.trim()).filter(f => f) : []
        };

        // 确保 category_id 为数字或 null
        if (formData.category_id === '') {
          formData.category_id = null;
        } else {
          formData.category_id = parseInt(formData.category_id);
        }

        if (showEditModal.value) {
          await apiService.updateProduct(editingId.value, formData);
          emit('show-message', '商品更新成功', 'success');
        } else {
          await apiService.createProduct(formData);
          emit('show-message', '商品创建成功', 'success');
        }
        closeModal();
        fetchData();
      } catch (error) {
        console.error('保存商品失败:', error);
        const errorMsg = error.response?.data?.message || '保存商品失败';
        emit('show-message', errorMsg, 'error');
      }
    };

    // 删除商品
    const remove = (product) => {
      emit('confirm', `确定要删除商品 "${product.name}" 吗？`, async () => {
        try {
          await apiService.deleteProduct(product.id);
          emit('show-message', '商品删除成功');
          fetchData();
        } catch (error) {
          console.error('删除商品失败:', error);
          const errorMsg = error.response?.data?.message || '删除商品失败';
          emit('show-message', errorMsg, 'error');
        }
      });
    };

    // 关闭模态框
    const closeModal = () => {
      showAddModal.value = false;
      showEditModal.value = false;
      productForm.value = {
        name: '',
        description: '',
        price: 0,
        stock: 0,
        category_id: '',
        brand: '',
        model: '',
        color: '',
        is_active: true
      };
      imagesText.value = '';
      featuresText.value = '';
      productImages.value = [];
      imageUrlInput.value = '';
      editingId.value = null;
    };

    onMounted(() => {
      fetchData();
      fetchCategories();
    });

    // 组件销毁时，销毁编辑器
    onBeforeUnmount(() => {
      const editor = editorRef.value;
      if (editor) {
        editor.destroy();
      }
    });

    return {
      products,
      categories,
      searchQuery,
      categoryFilter,
      showAddModal,
      showEditModal,
      productForm,
      imagesText,
      featuresText,
      productImages,
      imageUrlInput,
      pagination,
      editorRef,
      toolbarConfig,
      editorConfig,
      handleCreated,
      handleImageUpload,
      addImageByUrl,
      removeImage,
      fetchData,
      handleSearch,
      handlePageChange,
      handlePerPageChange,
      toggleStatus,
      edit,
      saveProduct,
      remove,
      closeModal
    };
  }
};
</script>
