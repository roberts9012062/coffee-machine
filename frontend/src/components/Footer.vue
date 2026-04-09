<template>
  <footer class="bg-gray-800 text-white py-10">
    <div class="container mx-auto px-4">
      <div class="grid grid-cols-1 md:grid-cols-4 gap-8">
        <!-- 关于我们 -->
        <div>
          <h3 class="text-xl font-bold mb-4">{{ siteConfig.site_name }}</h3>
          <p class="text-gray-400 mb-4">
            {{ siteConfig.site_description }}
          </p>
          <div class="flex space-x-4">
            <a href="#" class="text-gray-400 hover:text-white">
              <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                <path d="M24 4.557c-.883.392-1.832.656-2.828.775 1.017-.609 1.798-1.574 2.165-2.724-.951.564-2.005.974-3.127 1.195-.897-.957-2.178-1.555-3.594-1.555-3.179 0-5.515 2.966-4.797 6.045-4.091-.205-7.719-2.165-10.148-5.144-1.29 2.213-.669 5.108 1.523 6.574-.806-.026-1.566-.247-2.229-.616-.054 2.281 1.581 4.415 3.949 4.89-.693.188-1.452.232-2.224.084.626 1.956 2.444 3.379 4.6 3.419-2.07 1.623-4.678 2.348-7.29 2.04 2.179 1.397 4.768 2.212 7.548 2.212 9.142 0 14.307-7.721 13.995-14.646.962-.695 1.797-1.562 2.457-2.549z"></path>
              </svg>
            </a>
            <a href="#" class="text-gray-400 hover:text-white">
              <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                <path d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z"></path>
              </svg>
            </a>
            <a href="#" class="text-gray-400 hover:text-white">
              <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                <path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.069 1.266-.148 4.771-1.699 4.919-4.919.058-1.265.07-1.644.07-4.849 0-3.204-.013-3.583-.07-4.849-.069-1.265-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849zm0-2.163c-3.259 0-3.667.014-4.947.072-4.358.2-6.78 2.618-6.98 6.98-.059 1.281-.073 1.689-.073 4.948 0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98 1.281.058 1.689.072 4.948.072 3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98-1.281-.059-1.69-.073-4.949-.073zm0 5.838c-3.403 0-6.162 2.759-6.162 6.162s2.759 6.163 6.162 6.163 6.162-2.759 6.162-6.163c0-3.403-2.759-6.162-6.162-6.162zm0 10.162c-2.209 0-4-1.79-4-4 0-2.209 1.791-4 4-4s4 1.791 4 4c0 2.21-1.791 4-4 4zm6.406-11.845c-.796 0-1.441.645-1.441 1.44s.645 1.44 1.441 1.44c.795 0 1.439-.645 1.439-1.44s-.644-1.44-1.439-1.44z"></path>
              </svg>
            </a>
          </div>
        </div>
        
        <!-- 快速链接 -->
        <div>
          <h3 class="text-lg font-semibold mb-4">快速链接</h3>
          <div v-if="quickLinkStore.loading && quickLinkStore.links.length === 0" class="text-gray-400 text-sm">
            加载中...
          </div>
          <div v-else-if="quickLinkStore.error && quickLinkStore.links.length === 0" class="text-red-400 text-sm">
            {{ quickLinkStore.error }}
          </div>
          <ul v-else class="space-y-2">
            <li v-for="link in quickLinkStore.links" :key="link.id">
              <a 
                v-if="link.url.startsWith('http')" 
                :href="link.url" 
                target="_blank" 
                class="text-gray-400 hover:text-white flex items-center"
                @click="trackClick(link.id)"
              >
                <i v-if="link.icon && !link.icon.includes('/')" :class="[link.icon, 'mr-2']"></i>
                <img v-else-if="link.icon" :src="link.icon" class="w-4 h-4 mr-2 object-contain">
                {{ link.title }}
              </a>
              <router-link 
                v-else 
                :to="link.url" 
                class="text-gray-400 hover:text-white flex items-center"
                @click="trackClick(link.id)"
              >
                <i v-if="link.icon && !link.icon.includes('/')" :class="[link.icon, 'mr-2']"></i>
                <img v-else-if="link.icon" :src="link.icon" class="w-4 h-4 mr-2 object-contain">
                {{ link.title }}
              </router-link>
            </li>
            <li v-if="quickLinkStore.links.length === 0">
                <span class="text-gray-500 text-sm">暂无链接</span>
            </li>
          </ul>
        </div>
        
        <!-- 联系我们 -->
        <div>
          <h3 class="text-lg font-semibold mb-4">联系我们</h3>
          <ul class="space-y-3">
            <li v-if="siteConfig.contact_address" class="flex items-start">
              <svg class="w-5 h-5 text-gray-400 mr-2 mt-0.5 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z"></path>
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z"></path>
              </svg>
              <span class="text-gray-400">{{ siteConfig.contact_address }}</span>
            </li>
            <li v-if="siteConfig.contact_phone" class="flex items-center">
              <svg class="w-5 h-5 text-gray-400 mr-2 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z"></path>
              </svg>
              <span class="text-gray-400">{{ siteConfig.contact_phone }}</span>
            </li>
            <li v-if="siteConfig.contact_email" class="flex items-center">
              <svg class="w-5 h-5 text-gray-400 mr-2 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"></path>
              </svg>
              <span class="text-gray-400">{{ siteConfig.contact_email }}</span>
            </li>
            <li v-if="siteConfig.contact_hours" class="flex items-start">
              <svg class="w-5 h-5 text-gray-400 mr-2 mt-0.5 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"></path>
              </svg>
              <span class="text-gray-400">{{ siteConfig.contact_hours }}</span>
            </li>
            <li v-if="siteConfig.contact_other" class="flex items-start">
              <svg class="w-5 h-5 text-gray-400 mr-2 mt-0.5 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path>
              </svg>
              <span class="text-gray-400">{{ siteConfig.contact_other }}</span>
            </li>
            <!-- 如果没有配置任何联系信息，显示默认信息 -->
            <li v-if="!siteConfig.contact_address && !siteConfig.contact_phone && !siteConfig.contact_email" class="text-gray-500 text-sm">
              请在后台配置联系信息
            </li>
          </ul>
        </div>
        
        <!-- 订阅 -->
        <div>
          <h3 class="text-lg font-semibold mb-4">订阅我们</h3>
          <p class="text-gray-400 mb-4">
            订阅我们的邮件，获取最新的产品信息和促销活动。
          </p>
          <form class="flex">
            <input 
              type="email" 
              placeholder="您的邮箱" 
              class="flex-1 px-4 py-2 bg-gray-700 text-white rounded-l-md focus:outline-none focus:ring-2 focus:ring-primary"
            >
            <button 
              type="submit" 
              class="bg-primary hover:bg-primary-dark text-white px-4 py-2 rounded-r-md"
            >
              订阅
            </button>
          </form>
        </div>
      </div>
      
      <!-- 版权信息 -->
      <div class="mt-10 pt-6 border-t border-gray-700 text-center text-gray-400">
        <p>{{ siteConfig.site_copyright }}</p>
        <p v-if="siteConfig.site_icp" class="mt-2 text-sm text-gray-500">{{ siteConfig.site_icp }}</p>
      </div>
    </div>
  </footer>
</template>

<script>
import { siteConfig } from '../store/siteConfig'
import { quickLinkStore } from '../store/quickLinkStore'
import { apiService } from '../services/api'

export default {
  name: 'FooterComponent',
  data() {
      return {
          siteConfig,
          quickLinkStore
      }
  },
  mounted() {
    quickLinkStore.init();
  },
  beforeUnmount() {
    quickLinkStore.stopPolling();
  },
  methods: {
    trackClick(id) {
        apiService.trackQuickLinkClick(id).catch(err => console.error(err));
    }
  }
}
</script>
