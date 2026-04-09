<template>
  <div class="page-view min-h-screen bg-gray-50 dark:bg-gray-900 transition-colors duration-200">
    <div class="container mx-auto px-4 py-8">
      <div v-if="loading" class="flex justify-center items-center h-64">
        <div class="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-primary"></div>
      </div>
      
      <div v-else-if="error" class="text-center py-12">
        <h2 class="text-2xl font-bold text-gray-800 dark:text-white mb-4">页面加载失败</h2>
        <p class="text-gray-600 dark:text-gray-400 mb-6">{{ error }}</p>
        <router-link to="/" class="btn btn-primary">返回首页</router-link>
      </div>
      
      <div v-else-if="page" class="bg-white dark:bg-gray-800 rounded-lg shadow-md p-8">
        <h1 class="text-3xl font-bold text-gray-900 dark:text-white mb-6 text-center">{{ page.title }}</h1>
        <div class="prose dark:prose-invert max-w-none ql-editor" v-html="page.content"></div>
        
        <div class="mt-8 pt-6 border-t border-gray-200 dark:border-gray-700 text-sm text-gray-500 dark:text-gray-400 text-right">
          最后更新: {{ formatDate(page.updated_at) }}
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { apiService } from '../services/api';

export default {
  name: 'PageView',
  data() {
    return {
      page: null,
      loading: true,
      error: null
    };
  },
  watch: {
    '$route.params.slug': {
      immediate: true,
      handler(newSlug) {
        if (newSlug) {
          this.fetchPage(newSlug);
        }
      }
    }
  },
  methods: {
    async fetchPage(slug) {
      this.loading = true;
      this.error = null;
      try {
        const data = await apiService.getPageBySlug(slug);
        this.page = data;
        // Set document title
        document.title = `${data.title} - 咖啡机商城`;
      } catch (error) {
        console.error('Failed to fetch page:', error);
        if (error.response && error.response.status === 404) {
          this.error = '页面不存在';
        } else if (error.response && error.response.status === 401) {
          this.error = '请先登录后查看此页面';
        } else {
          this.error = '无法加载页面内容，请稍后重试';
        }
      } finally {
        this.loading = false;
      }
    },
    formatDate(dateString) {
      if (!dateString) return '';
      const date = new Date(dateString);
      return date.toLocaleDateString('zh-CN', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      });
    }
  }
};
</script>

<style>
/* Basic styles for rich text content if Tailwind prose plugin is not sufficient or available */
.prose img {
  max-width: 100%;
  height: auto;
  border-radius: 0.5rem;
}
.prose a {
  color: #3b82f6;
  text-decoration: underline;
}
.prose blockquote {
  border-left: 4px solid #e5e7eb;
  padding-left: 1rem;
  font-style: italic;
}
</style>
