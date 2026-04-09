import { createRouter, createWebHistory } from 'vue-router'

// 导入页面组件
import HomePage from '../views/Home.vue'
import ProductListPage from '../views/ProductList.vue'
import ProductDetailPage from '../views/ProductDetail.vue'
import PurchasePage from '../views/Purchase.vue'
import ProfilePage from '../views/Profile.vue'
import OrdersPage from '../views/Orders.vue'
import FavoritesPage from '../views/Favorites.vue'
import RegisterPage from '../views/Register.vue'
import LoginPage from '../views/Login.vue'
import PageView from '../views/PageView.vue'
import CartView from '../views/Cart.vue'
// 导入后台管理页面
import AdminDashboard from '../views/admin/AdminDashboard.vue'

const routes = [
  {
    path: '/',
    name: 'home',
    component: HomePage
  },
  {
    path: '/cart',
    name: 'cart',
    component: CartView,
    meta: { requiresAuth: true }
  },
  {
    path: '/pages/:slug',
    name: 'page',
    component: PageView
  },
  {
    path: '/products',
    name: 'products',
    component: ProductListPage
  },
  {
    path: '/product/:id',
    name: 'productDetail',
    component: ProductDetailPage,
    props: true
  },
  {
    path: '/purchase',
    name: 'purchase',
    component: PurchasePage,
    meta: { requiresAuth: true }
  },
  {
    path: '/profile',
    name: 'profile',
    component: ProfilePage,
    meta: { requiresAuth: true }
  },
  {
    path: '/orders',
    name: 'orders',
    component: OrdersPage,
    meta: { requiresAuth: true }
  },
  {
    path: '/favorites',
    name: 'favorites',
    component: FavoritesPage,
    meta: { requiresAuth: true }
  },
  {
    path: '/register',
    name: 'register',
    component: RegisterPage
  },
  {
    path: '/login',
    name: 'login',
    component: LoginPage
  },
  {
    path: '/admin',
    name: 'admin',
    component: AdminDashboard,
    meta: { requiresAuth: true, requiresAdmin: true }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 路由守卫，检查需要登录的页面
router.beforeEach((to, from, next) => {
  if (to.matched.some(record => record.meta.requiresAuth)) {
    // 检查是否已登录
    const token = localStorage.getItem('access_token')
    if (!token) {
      // 未登录，跳转到登录页面
      next({ name: 'login' })
      return
    }
    
    // 检查是否需要管理员权限
    if (to.matched.some(record => record.meta.requiresAdmin)) {
      // 获取用户信息
      const userStr = localStorage.getItem('user')
      if (userStr) {
        const user = JSON.parse(userStr)
        if (user.is_admin) {
          // 是管理员，允许访问
          next()
          return
        }
      }
      // 不是管理员，跳转到首页
      alert('您没有管理员权限，无法访问该页面')
      next({ name: 'home' })
      return
    }
    
    // 已登录且不需要管理员权限，继续访问
    next()
  } else {
    // 不需要登录的页面，直接访问
    next()
  }
})

export default router
