<template>
  <div>
    <!-- 页面标题 -->
    <h1 class="text-2xl font-bold mb-6">咖啡机商品列表</h1>
    
    <!-- 筛选条件 -->
    <div class="bg-white p-4 rounded-lg shadow-md mb-6">
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">分类筛选</label>
          <select v-model="filters.category_id" @change="fetchProducts" class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary">
            <option value="">全部分类</option>
            <option v-for="category in categories" :key="category.id" :value="category.id">
              {{ category.name }}
            </option>
          </select>
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">价格范围</label>
          <div class="flex space-x-2">
            <input 
              type="number" 
              v-model.number="filters.min_price" 
              placeholder="最低价格" 
              class="flex-1 px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
              min="0"
            >
            <span class="flex items-center text-gray-500">-</span>
            <input 
              type="number" 
              v-model.number="filters.max_price" 
              placeholder="最高价格" 
              class="flex-1 px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
              min="0"
            >
          </div>
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">搜索</label>
          <div class="flex">
            <input 
              type="text" 
              v-model="filters.search" 
              placeholder="搜索商品名称或描述" 
              class="flex-1 px-3 py-2 border border-gray-300 rounded-l-md focus:outline-none focus:ring-2 focus:ring-primary"
            >
            <button @click="fetchProducts" class="bg-primary text-white px-4 py-2 rounded-r-md hover:bg-primary-dark">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"></path>
              </svg>
            </button>
          </div>
        </div>
      </div>
      <div class="mt-4 flex justify-between items-center">
        <div>
          <button @click="resetFilters" class="text-sm text-primary hover:underline">
            重置筛选条件
          </button>
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">排序方式</label>
          <select v-model="filters.sort_by" @change="fetchProducts" class="px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary">
            <option value="price_asc">价格从低到高</option>
            <option value="price_desc">价格从高到低</option>
            <option value="rating_desc">评分从高到低</option>
            <option value="newest">最新上架</option>
          </select>
        </div>
      </div>
    </div>
    
    <!-- 商品列表 -->
    <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
      <div v-for="product in products" :key="product.id" class="card">
        <router-link :to="`/product/${product.id}`" class="block">
          <div class="h-48 bg-gray-200 flex items-center justify-center">
            <img :src="product.images[0]" :alt="product.name" class="object-cover w-full h-full">
          </div>
          <div class="p-4">
            <h3 class="text-lg font-medium mb-2">{{ product.name }}</h3>
            <div class="flex items-center mb-2">
              <div class="flex text-yellow-500">
                <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                  <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z"></path>
                </svg>
                <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                  <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z"></path>
                </svg>
                <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                  <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z"></path>
                </svg>
                <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                  <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z"></path>
                </svg>
                <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                  <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z"></path>
                </svg>
              </div>
              <span class="ml-2 text-gray-500 text-sm">({{ product.review_count }})</span>
            </div>
            <div class="flex justify-between items-center">
              <span class="text-xl font-bold text-primary">¥{{ product.price.toFixed(2) }}</span>
              <router-link :to="`/product/${product.id}`" class="btn btn-primary text-sm">
                查看详情
              </router-link>
            </div>
          </div>
        </router-link>
      </div>
    </div>
    
    <!-- 分页 -->
    <div class="flex justify-center mt-8">
      <nav class="inline-flex rounded-md shadow">
        <button 
          @click="changePage(currentPage - 1)" 
          :disabled="currentPage === 1" 
          class="px-3 py-2 text-sm font-medium text-gray-700 bg-white border border-gray-300 rounded-l-md hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed"
        >
          上一页
        </button>
        <button 
          v-for="page in totalPages" 
          :key="page" 
          @click="changePage(page)" 
          :class="[
            'px-4 py-2 text-sm font-medium border-t border-b',
            page === currentPage ? 'bg-primary text-white border-primary' : 'bg-white text-gray-700 border-gray-300 hover:bg-gray-50'
          ]"
        >
          {{ page }}
        </button>
        <button 
          @click="changePage(currentPage + 1)" 
          :disabled="currentPage === totalPages" 
          class="px-3 py-2 text-sm font-medium text-gray-700 bg-white border border-gray-300 rounded-r-md hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed"
        >
          下一页
        </button>
      </nav>
    </div>
  </div>
</template>

<script>
import { apiService } from '../services/api';

export default {
  name: 'ProductListPage',
  data() {
    return {
      products: [],
      categories: [],
      filters: {
        category_id: '',
        min_price: null,
        max_price: null,
        search: '',
        sort_by: 'price_asc'
      },
      currentPage: 1,
      perPage: 12,
      totalItems: 0,
      totalPages: 1,
      loading: false
    }
  },
  mounted() {
    this.fetchCategories();
    this.fetchProducts();
  },
  methods: {
    async fetchCategories() {
      try {
        const data = await apiService.getCategories();
        this.categories = data.categories;
      } catch (error) {
        console.error('获取分类失败:', error);
        // 使用默认分类数据
        this.categories = [
          { id: 1, name: '全自动咖啡机', description: '无需手动操作，一键完成咖啡制作' },
          { id: 2, name: '半自动咖啡机', description: '需要手动控制研磨和萃取过程' },
          { id: 3, name: '胶囊咖啡机', description: '使用预封装胶囊，简单快捷' },
          { id: 4, name: '滴滤咖啡机', description: '通过滤纸过滤，适合家庭使用' },
          { id: 5, name: '意式浓缩咖啡机', description: '高压萃取，制作意式咖啡' }
        ];
      }
    },
    async fetchProducts() {
      this.loading = true;
      try {
        const params = {
          page: this.currentPage,
          per_page: this.perPage,
          category_id: this.filters.category_id,
          search: this.filters.search,
          min_price: this.filters.min_price,
          max_price: this.filters.max_price
        };
        const data = await apiService.getProducts(params);
        this.products = data.products;
        this.totalItems = data.total;
        this.totalPages = data.pages;
      } catch (error) {
        console.error('获取商品列表失败:', error);
        // 保留原有数据，不影响用户体验
      } finally {
        this.loading = false;
      }
    },
    changePage(page) {
      if (page >= 1 && page <= this.totalPages) {
        this.currentPage = page;
        this.fetchProducts();
      }
    },
    resetFilters() {
      this.filters = {
        category_id: '',
        min_price: null,
        max_price: null,
        search: '',
        sort_by: 'price_asc'
      };
      this.currentPage = 1;
      this.fetchProducts();
    }
  }
}
</script>
