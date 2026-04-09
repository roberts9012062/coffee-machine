<template>
  <div class="transition-colors duration-200" style="background-color: transparent;">
    <!-- 全局消息 -->
    <GlobalMessage 
      :show="showMessage" 
      :message="message" 
      :type="messageType"
      @close="hideMessage"
    />
    
    <!-- 确认对话框 -->
    <ConfirmModal
      :show="showConfirmModal"
      :message="confirmMessage"
      @confirm="executeConfirm"
      @cancel="cancelConfirm"
    />
    
    <!-- 内容区域 -->
    <div class="container mx-auto px-4 py-6" style="background-color: transparent;">
      <div class="grid grid-cols-1 lg:grid-cols-4 gap-6">
        <!-- 侧边导航 -->
        <AdminSidebar
          :active-section="activeSection"
          :menu-items="adminMenus"
          @menu-change="handleMenuChange"
        />
        
        <!-- 主内容区 -->
        <main class="lg:col-span-3">
          <div class="bg-container rounded-lg shadow-md p-6 transition-colors">
            <!-- 动态加载管理模块 -->
            <component 
              :is="currentComponent" 
              @show-message="showGlobalMessage"
              @confirm="confirm"
            />
          </div>
        </main>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { useMessage } from '../../composables/useMessage';
import { useTheme } from '../../composables/useTheme';
import { useConfirm } from '../../composables/useConfirm';

// 公共组件
import GlobalMessage from '../../components/admin/GlobalMessage.vue';
import ConfirmModal from '../../components/admin/ConfirmModal.vue';
import AdminSidebar from '../../components/admin/AdminSidebar.vue';

// 管理模块组件（按需加载）
import DashboardStats from './modules/DashboardStats.vue';
import ProductManagement from './modules/ProductManagement.vue';
import UserManagement from './modules/UserManagement.vue';
import FeaturedManagement from './modules/FeaturedManagement.vue';
import OrderManagement from './modules/OrderManagement.vue';
import CategoryManagement from './modules/CategoryManagement.vue';
import ReviewManagement from './modules/ReviewManagement.vue';
import AdManagement from './modules/AdManagement.vue';
import MenuManagement from './modules/MenuManagement.vue';
import QuickLinkManagement from './modules/QuickLinkManagement.vue';
import PageManagement from './modules/PageManagement.vue';
import CartManagement from './modules/CartManagement.vue';
import EmailSettings from './modules/EmailSettings.vue';
import BasicSettings from './modules/BasicSettings.vue';
import StyleManagement from './StyleManagement.vue';

export default {
  name: 'AdminDashboard',
  components: {
    GlobalMessage,
    ConfirmModal,
    AdminSidebar,
    DashboardStats,
    ProductManagement,
    UserManagement,
    FeaturedManagement,
    OrderManagement,
    CategoryManagement,
    ReviewManagement,
    AdManagement,
    MenuManagement,
    QuickLinkManagement,
    PageManagement,
    CartManagement,
    EmailSettings,
    BasicSettings,
    StyleManagement
  },
  setup() {
    const router = useRouter();
    const activeSection = ref('dashboard');

    // 使用组合式函数
    const { showMessage, message, messageType, showGlobalMessage, hideMessage } = useMessage();
    const { showConfirmModal, confirmMessage, confirm, cancelConfirm, executeConfirm } = useConfirm();

    // 菜单配置
    const adminMenus = ref([
      { 
        id: 'dashboard', 
        label: '数据概览', 
        icon: 'M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z'
      },
      { 
        id: 'basic_settings', 
        label: '网站设置', 
        icon: 'M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z M15 12a3 3 0 11-6 0 3 3 0 016 0z'
      },
      { 
        id: 'users', 
        label: '用户管理', 
        icon: 'M12 4.354a4 4 0 110 5.292M15 21H3v-1a6 6 0 0112 0v1zm0 0h6v-1a6 6 0 00-9-5.197M13 7a4 4 0 11-8 0 4 4 0 018 0z'
      },
      { 
        id: 'products', 
        label: '商品管理', 
        icon: 'M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4'
      },
      { 
        id: 'categories', 
        label: '分类管理', 
        icon: 'M7 21a4 4 0 01-4-4V5a2 2 0 012-2h4a2 2 0 012 2v12a4 4 0 01-4 4zm0 0h12a2 2 0 002-2v-4a2 2 0 00-2-2h-2.343M11 7.343l1.657-1.657a2 2 0 012.828 0l2.829 2.829a2 2 0 010 2.828l-8.486 8.485M7 17h.01'
      },
      { 
        id: 'orders', 
        label: '订单管理', 
        icon: 'M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-3 7h3m-3 4h3m-6-4h.01M9 16h.01'
      },
      { 
        id: 'reviews', 
        label: '评论管理', 
        icon: 'M7 8h10M7 12h4m1 8l-4-4H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-3l-4 4z'
      },
      { 
        id: 'featured', 
        label: '热门推荐', 
        icon: 'M11.049 2.927c.3-.921 1.603-.921 1.902 0l1.519 4.674a1 1 0 00.95.69h4.915c.969 0 1.371 1.24.588 1.81l-3.976 2.888a1 1 0 00-.363 1.118l1.518 4.674c.3.922-.755 1.688-1.538 1.118l-3.976-2.888a1 1 0 00-1.176 0l-3.976 2.888c-.783.57-1.838-.197-1.538-1.118l1.518-4.674a1 1 0 00-.363-1.118l-3.976-2.888c-.784-.57-.38-1.81.588-1.81h4.914a1 1 0 00.951-.69l1.519-4.674z'
      },
      { 
        id: 'ads', 
        label: '广告管理', 
        icon: 'M15 5v2m0 4v2m0 4v2M5 5a2 2 0 00-2 2v3a2 2 0 110 4v3a2 2 0 002 2h14a2 2 0 002-2v-3a2 2 0 110-4V7a2 2 0 00-2-2H5z'
      },
      { 
        id: 'menus', 
        label: '菜单管理', 
        icon: 'M4 6h16M4 12h16M4 18h16'
      },
      { 
        id: 'quick_links', 
        label: '快捷链接', 
        icon: 'M13.828 10.172a4 4 0 00-5.656 0l-4 4a4 4 0 105.656 5.656l1.102-1.101m-.758-4.899a4 4 0 005.656 0l4-4a4 4 0 00-5.656-5.656l-1.1 1.1'
      },
      { 
        id: 'pages', 
        label: '页面管理', 
        icon: 'M7 21h10a2 2 0 002-2V9.414a1 1 0 00-.293-.707l-5.414-5.414A1 1 0 0012.586 3H7a2 2 0 00-2 2v14a2 2 0 002 2z'
      },
      { 
        id: 'carts', 
        label: '购物车管理', 
        icon: 'M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 11-4 0 2 2 0 014 0z'
      },
      { 
        id: 'email_settings', 
        label: '邮箱配置', 
        icon: 'M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z'
      },
      { 
        id: 'styles', 
        label: '样式管理', 
        icon: 'M7 21a4 4 0 01-4-4V5a2 2 0 012-2h4a2 2 0 012 2v12a4 4 0 01-4 4zm0 0h12a2 2 0 002-2v-4a2 2 0 00-2-2h-2.343M11 7.343l1.657-1.657a2 2 0 012.828 0l2.829 2.829a2 2 0 010 2.828l-8.486 8.485M7 17h.01'
      }
    ]);

    // 组件映射（已创建的模块）
    const componentMap = {
      dashboard: DashboardStats,
      basic_settings: BasicSettings,
      users: UserManagement,
      products: ProductManagement,
      categories: CategoryManagement,
      orders: OrderManagement,
      reviews: ReviewManagement,
      featured: FeaturedManagement,
      ads: AdManagement,
      menus: MenuManagement,
      quick_links: QuickLinkManagement,
      pages: PageManagement,
      carts: CartManagement,
      email_settings: EmailSettings,
      styles: StyleManagement
    };

    // 当前组件
    const currentComponent = computed(() => {
      return componentMap[activeSection.value] || DashboardStats;
    });

    // 处理菜单切换
    const handleMenuChange = (sectionId) => {
      activeSection.value = sectionId;
    };

    // 检查登录状态
    const checkAuth = () => {
      const token = localStorage.getItem('access_token');
      const user = JSON.parse(localStorage.getItem('user') || '{}');
      
      if (!token || !user.is_admin) {
        router.push('/login');
      }
    };

    onMounted(() => {
      checkAuth();
    });

    return {
      activeSection,
      adminMenus,
      currentComponent,
      showMessage,
      message,
      messageType,
      showConfirmModal,
      confirmMessage,
      handleMenuChange,
      showGlobalMessage,
      hideMessage,
      confirm,
      cancelConfirm,
      executeConfirm
    };
  }
};
</script>
