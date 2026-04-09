<template>
  <!-- 前台头部菜单 -->
  <header v-if="!isAdminRoute" class="bg-white shadow-md sticky top-0 z-50">
    <div class="container mx-auto px-4 py-3 flex justify-between items-center">
      <!-- Logo -->
      <div class="flex items-center space-x-2">
        <router-link to="/" class="text-xl font-bold text-primary flex items-center">
          <img v-if="siteConfig.site_logo" :src="siteConfig.site_logo" :alt="siteConfig.site_name" class="h-10 w-auto mr-2 object-contain">
          <span v-else>{{ siteConfig.site_name }}</span>
        </router-link>
      </div>
      
      <!-- 导航菜单 -->
      <nav class="hidden md:flex space-x-8">
        <template v-for="menu in menus" :key="menu.id">
            <div v-if="menu.is_active && (!menu.requires_auth || isLoggedIn)" class="relative group">
                <router-link 
                    :to="menu.url" 
                    class="text-gray-700 hover:text-primary font-medium flex items-center py-2"
                    :class="{'text-primary': $route.path === menu.url}"
                >
                  <i v-if="menu.icon && !menu.icon.startsWith('<')" :class="['mr-1', menu.icon]"></i>
                  <span v-else-if="menu.icon" class="mr-1" v-html="menu.icon"></span>
                  {{ menu.title }}
                  <svg v-if="menu.children && menu.children.length > 0" class="w-4 h-4 ml-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"></path>
                  </svg>
                </router-link>
                
                <!-- 二级菜单下拉 -->
                <div 
                    v-if="menu.children && menu.children.length > 0"
                    class="absolute left-0 mt-0 w-48 bg-white rounded-md shadow-lg py-1 z-20 hidden group-hover:block"
                >
                    <template v-for="child in menu.children" :key="child.id">
                        <router-link 
                            v-if="child.is_active && (!child.requires_auth || isLoggedIn)"
                            :to="child.url"
                            class="block px-4 py-2 text-sm text-gray-700 hover:bg-gray-100 hover:text-primary"
                        >
                            {{ child.title }}
                        </router-link>
                    </template>
                </div>
            </div>
        </template>
      </nav>
      
      <!-- 用户菜单 -->
      <div class="flex items-center space-x-4">
        <router-link to="/cart" class="text-gray-700 hover:text-primary relative group">
          <div class="relative">
            <svg class="w-6 h-6 transform group-hover:scale-110 transition-transform duration-200" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 11-4 0 2 2 0 014 0z"></path>
            </svg>
            <transition enter-active-class="transition ease-out duration-200" enter-from-class="transform scale-0 opacity-0" enter-to-class="transform scale-100 opacity-100" leave-active-class="transition ease-in duration-150" leave-from-class="transform scale-100 opacity-100" leave-to-class="transform scale-0 opacity-0">
              <span 
                v-if="cartCount > 0" 
                :key="cartCount"
                class="absolute -top-2 -left-2 bg-red-500 text-white text-xs font-bold rounded-full h-5 w-5 flex items-center justify-center shadow-sm"
              >
                {{ cartCount > 99 ? '99+' : cartCount }}
              </span>
            </transition>
          </div>
        </router-link>
        
        <div v-if="isLoggedIn" class="relative" ref="userMenuContainer">
          <button 
            class="flex items-center space-x-2 text-gray-700 hover:text-primary" 
            @mouseenter="showUserMenu" 
            @mouseleave="startHideTimer"
          >
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"></path>
            </svg>
            <span class="hidden md:inline">个人中心</span>
          </button>
          <!-- 下拉菜单 -->
          <div 
            class="absolute right-0 mt-2 w-48 bg-white rounded-md shadow-lg py-1 z-10" 
            :class="{ 'hidden': !showMenu }"
            @mouseenter="showUserMenu"
            @mouseleave="startHideTimer"
          >
            <!-- 管理员入口 -->
            <router-link 
              v-if="user && user.is_admin" 
              to="/admin" 
              class="block px-4 py-2 text-sm font-bold text-primary hover:bg-gray-100 border-b border-gray-100"
            >
              <div class="flex items-center">
                 <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6V4m0 2a2 2 0 100 4m0-4a2 2 0 110 4m-6 8a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4m6 6v10m6-2a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4"></path></svg>
                 后台管理
              </div>
            </router-link>
            
            <router-link to="/profile" class="block px-4 py-2 text-sm text-gray-700 hover:bg-gray-100">
              我的账户
            </router-link>
            <router-link to="/orders" class="block px-4 py-2 text-sm text-gray-700 hover:bg-gray-100">
              我的订单
            </router-link>
            <router-link to="/favorites" class="block px-4 py-2 text-sm text-gray-700 hover:bg-gray-100">
              我的收藏
            </router-link>
            <div class="border-t border-gray-100 my-1"></div>
            <button @click="logout" class="block w-full text-left px-4 py-2 text-sm text-red-600 hover:bg-gray-100">
              退出登录
            </button>
          </div>
        </div>
        <div v-else class="flex space-x-2">
          <router-link to="/login" class="btn btn-secondary">
            登录
          </router-link>
          <router-link to="/register" class="btn btn-primary">
            注册
          </router-link>
        </div>
      </div>
      
      <!-- 移动端菜单按钮 -->
      <button class="md:hidden text-gray-700 hover:text-primary" @click="showMobileMenu = !showMobileMenu">
        <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"></path>
        </svg>
      </button>
    </div>

    <!-- 移动端菜单抽屉 -->
    <div v-if="showMobileMenu" class="md:hidden fixed inset-0 z-40 flex">
        <div class="fixed inset-0 bg-black bg-opacity-50" @click="showMobileMenu = false"></div>
        <div class="relative flex-1 flex flex-col max-w-xs w-full bg-white h-full shadow-xl overflow-y-auto">
            <div class="flex items-center justify-between p-4 border-b">
                <div class="text-xl font-bold text-primary">菜单</div>
                <button @click="showMobileMenu = false" class="text-gray-500 hover:text-gray-700">
                    <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path>
                    </svg>
                </button>
            </div>
            <nav class="flex-1 p-4 space-y-2">
                <template v-for="menu in menus" :key="menu.id">
                    <div v-if="menu.is_active && (!menu.requires_auth || isLoggedIn)">
                        <div class="flex items-center justify-between" @click="toggleMobileSubMenu(menu.id)">
                            <router-link 
                                :to="menu.url" 
                                class="block py-2 text-gray-700 hover:text-primary font-medium"
                                @click="!menu.children?.length && (showMobileMenu = false)"
                            >
                                {{ menu.title }}
                            </router-link>
                            <button v-if="menu.children && menu.children.length > 0" class="p-2 focus:outline-none">
                                <svg 
                                    class="w-4 h-4 transition-transform duration-200" 
                                    :class="{'transform rotate-180': mobileExpandedMenus.includes(menu.id)}"
                                    fill="none" stroke="currentColor" viewBox="0 0 24 24"
                                >
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"></path>
                                </svg>
                            </button>
                        </div>
                        
                        <!-- 移动端子菜单 -->
                        <div v-if="menu.children && menu.children.length > 0 && mobileExpandedMenus.includes(menu.id)" class="pl-4 space-y-2 bg-gray-50 rounded-md py-2 mt-1">
                            <template v-for="child in menu.children" :key="child.id">
                                <router-link 
                                    v-if="child.is_active && (!child.requires_auth || isLoggedIn)"
                                    :to="child.url"
                                    class="block py-2 px-2 text-sm text-gray-600 hover:text-primary"
                                    @click="showMobileMenu = false"
                                >
                                    {{ child.title }}
                                </router-link>
                            </template>
                        </div>
                    </div>
                </template>
                
                <!-- 移动端用户菜单 -->
                <div v-if="isLoggedIn" class="border-t border-gray-100 pt-4 mt-4">
                    <div class="px-2 text-xs font-semibold text-gray-400 uppercase tracking-wider mb-2">个人中心</div>
                    <router-link 
                        v-if="user && user.is_admin" 
                        to="/admin" 
                        class="block py-2 px-2 text-primary font-bold flex items-center"
                        @click="showMobileMenu = false"
                    >
                        <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6V4m0 2a2 2 0 100 4m0-4a2 2 0 110 4m-6 8a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4m6 6v10m6-2a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4"></path></svg>
                        后台管理
                    </router-link>
                    <router-link to="/profile" class="block py-2 px-2 text-gray-700 hover:text-primary" @click="showMobileMenu = false">我的账户</router-link>
                    <router-link to="/orders" class="block py-2 px-2 text-gray-700 hover:text-primary" @click="showMobileMenu = false">我的订单</router-link>
                    <router-link to="/favorites" class="block py-2 px-2 text-gray-700 hover:text-primary" @click="showMobileMenu = false">我的收藏</router-link>
                    <button @click="logout(); showMobileMenu = false" class="block w-full text-left py-2 px-2 text-red-600 hover:text-red-700">退出登录</button>
                </div>
                <div v-else class="border-t border-gray-100 pt-4 mt-4 space-y-2 px-2">
                    <router-link to="/login" class="block w-full text-center btn btn-secondary" @click="showMobileMenu = false">登录</router-link>
                    <router-link to="/register" class="block w-full text-center btn btn-primary" @click="showMobileMenu = false">注册</router-link>
                </div>
            </nav>
        </div>
    </div>
  </header>
  
  <!-- 后台头部菜单 -->
  <header v-else class="bg-white dark:bg-gray-800 shadow-md sticky top-0 z-50 transition-colors">
    <div class="container mx-auto px-4 py-3 flex justify-between items-center">
      <!-- Logo -->
      <div class="text-xl font-bold text-primary">
        咖啡机商城 - 后台管理
      </div>
      
      <!-- 用户信息和退出登录 -->
      <div class="flex items-center space-x-4">
        <button 
          @click="goHome" 
          class="flex items-center space-x-1 text-primary hover:text-primary-dark hover:bg-primary-50 dark:hover:bg-gray-700 px-3 py-2 rounded-md transition-colors duration-200"
          title="返回商城首页"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6"></path>
          </svg>
          <span class="font-medium">回到首页</span>
        </button>
        <span class="text-gray-700 dark:text-gray-200 border-l pl-4 border-gray-200 dark:border-gray-600">{{ user?.username || '管理员' }}</span>
        <button @click="logout" class="btn btn-secondary">
          退出登录
        </button>
      </div>
    </div>
  </header>
</template>

<script>
import { apiService } from '../services/api'
import { siteConfig } from '../store/siteConfig'

export default {
  name: 'HeaderComponent',
  data() {
    return {
      siteConfig,
      isLoggedIn: false,
      showMenu: false,
      showMobileMenu: false,
      mobileExpandedMenus: [],
      hideTimer: null,
      user: null,
      menus: [],
      cartCount: 0
    }
  },
  computed: {
    // 判断当前是否为后台路由
    isAdminRoute() {
      return this.$route.path.startsWith('/admin')
    }
  },
  mounted() {
    // 检查是否已登录
    this.checkLoginStatus()
    this.fetchMenus()
    
    // 监听路由变化，实时更新登录状态和用户信息
    this.$router.afterEach(() => {
      this.checkLoginStatus()
    })
    
    // Listen for cart updates
    window.addEventListener('cart-updated', this.updateCartCount)
    // Initial fetch
    if (this.isLoggedIn) {
      this.updateCartCount()
    }
  },
  beforeUnmount() {
    // 组件卸载前清除定时器
    this.clearHideTimer()
    window.removeEventListener('cart-updated', this.updateCartCount)
  },
  methods: {
    checkLoginStatus() {
      const token = localStorage.getItem('access_token')
      this.isLoggedIn = !!token
      
      // 获取用户信息
      const userStr = localStorage.getItem('user')
      if (userStr) {
        this.user = JSON.parse(userStr)
      } else {
        this.user = null
      }
    },
    logout() {
      // 清除本地存储的token和用户信息
      localStorage.removeItem('access_token')
      localStorage.removeItem('user')
      this.isLoggedIn = false
      this.user = null
      // 跳转到首页
      this.$router.push('/')
    },
    showUserMenu() {
      // 显示菜单，清除任何待执行的隐藏定时器
      this.clearHideTimer()
      this.showMenu = true
    },
    startHideTimer() {
      // 设置延迟隐藏，给用户足够时间从按钮移动到菜单
      this.clearHideTimer()
      this.hideTimer = setTimeout(() => {
        this.showMenu = false
      }, 200) // 200毫秒延迟
    },
    clearHideTimer() {
      // 清除隐藏定时器
      if (this.hideTimer) {
        clearTimeout(this.hideTimer)
        this.hideTimer = null
      }
    },
    async fetchMenus() {
      // 先尝试从本地存储获取缓存菜单，实现"快速加载"
      const cachedMenus = localStorage.getItem('app_menus')
      if (cachedMenus) {
        try {
           this.menus = JSON.parse(cachedMenus)
        } catch(e) { console.error('Parsed cached menu error', e)}
      }

      try {
        const data = await apiService.getMenus()
        this.menus = data.menus || []
        // 更新缓存
        localStorage.setItem('app_menus', JSON.stringify(this.menus))
      } catch (error) {
        console.error('获取菜单失败:', error)
      }
    },
    toggleMobileSubMenu(id) {
        const index = this.mobileExpandedMenus.indexOf(id);
        if (index > -1) {
            this.mobileExpandedMenus.splice(index, 1);
        } else {
            this.mobileExpandedMenus.push(id);
        }
    },
    goHome() {
        // 记录点击次数
        const count = parseInt(localStorage.getItem('admin_back_home_clicks') || '0');
        localStorage.setItem('admin_back_home_clicks', count + 1);
        
        // 跳转到前台首页
        this.$router.push('/');
    },
    async updateCartCount() {
      if (!this.isLoggedIn) return;
      try {
        const data = await apiService.getCart();
        // Calculate total quantity of items
        const count = (data.items || []).reduce((sum, item) => sum + item.quantity, 0);
        this.cartCount = count;
      } catch (error) {
        console.error('Failed to update cart count:', error);
      }
    }
  }
}
</script>
