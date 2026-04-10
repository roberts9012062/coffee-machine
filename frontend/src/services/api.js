import axios from 'axios';

// 创建axios实例
const api = axios.create({
  baseURL: '/api', // 使用相对路径，通过Vite代理转发
  timeout: 10000, // 请求超时时间
  headers: {
    'Content-Type': 'application/json'
  }
});

// 请求拦截器，添加JWT token
api.interceptors.request.use(
  config => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers['Authorization'] = `Bearer ${token}`;
    }
    return config;
  },
  error => {
    return Promise.reject(error);
  }
);

// 响应拦截器，处理错误
api.interceptors.response.use(
  response => {
    return response.data;
  },
  error => {
    if (error.response) {
      // 服务器返回错误状态码
      switch (error.response.status) {
        case 401:
        case 422:
          // 未授权或认证失败，清除token并跳转到登录页
          localStorage.removeItem('access_token');
          localStorage.removeItem('user');
          window.location.href = '/login';
          break;
        case 403:
          console.error('权限不足');
          break;
        case 404:
          console.error('请求资源不存在');
          break;
        case 500:
          console.error('服务器内部错误');
          break;
        default:
          console.error('请求失败:', error.response.data.message || '未知错误');
      }
    } else if (error.request) {
      // 请求已发出，但未收到响应
      console.error('网络错误，无法连接到服务器');
    } else {
      // 请求配置错误
      console.error('请求配置错误:', error.message);
    }
    return Promise.reject(error);
  }
);

// 导出API服务
export default api;

// 导出API方法
export const apiService = {
  // 用户认证
  register: (data) => api.post('/users/register', data),
  login: (data) => api.post('/users/login', data),
  adminLogin: (data) => api.post('/users/admin/login', data),
  getProfile: () => api.get('/users/profile'),
  updateProfile: (data) => api.put('/users/profile', data),
  
  // 管理员相关
  getAllUsers: (params) => api.get('/users/users', { params }),
  getUser: (id) => api.get(`/users/users/${id}`),
  createUser: (data) => api.post('/users/users', data),
  updateUser: (id, data) => api.put(`/users/users/${id}`, data),
  deleteUser: (id) => api.delete(`/users/users/${id}`),
  getDashboardStats: () => api.get('/users/admin/dashboard/stats'),
  
  // 商品相关
  getProducts: (params) => api.get('/products', { params }),
  getProduct: (id) => api.get(`/products/${id}`),
  getFeaturedProducts: () => api.get('/products/featured'),
  createProduct: (data) => api.post('/products', data),
  updateProduct: (id, data) => api.put(`/products/${id}`, data),
  deleteProduct: (id) => api.delete(`/products/${id}`),
  
  // 分类相关
  getCategories: () => api.get('/categories'),
  createCategory: (data) => api.post('/categories', data),
  updateCategory: (id, data) => api.put(`/categories/${id}`, data),
  deleteCategory: (id) => api.delete(`/categories/${id}`),
  
  // 购物车相关
  getCart: () => api.get('/cart'),
  addToCart: (data) => api.post('/cart/items', data),
  updateCartItem: (itemId, quantity) => api.put(`/cart/items/${itemId}`, { quantity }),
  removeCartItem: (itemId) => api.delete(`/cart/items/${itemId}`),
  clearCart: () => api.delete('/cart'),
  
  // 风格管理相关
  getThemes: () => api.get('/themes/'),
  createTheme: (data) => api.post('/themes/', data),
  getTheme: (id) => api.get(`/themes/${id}`),
  updateTheme: (id, data) => api.put(`/themes/${id}`, data),
  deleteTheme: (id) => api.delete(`/themes/${id}`),
  activateTheme: (id) => api.post(`/themes/${id}/activate`),
  getActiveTheme: () => api.get('/themes/active'),
  publishTheme: (id) => api.post(`/themes/${id}/publish`),
  setDefaultTheme: (id) => api.post(`/themes/${id}/set-default`),
  getThemeVersions: (id) => api.get(`/themes/${id}/versions`),
  rollbackTheme: (id, versionId) => api.post(`/themes/${id}/rollback/${versionId}`),
  importTheme: (file) => {
    const formData = new FormData();
    formData.append('file', file);
    return api.post('/themes/import', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    });
  },
  exportTheme: (id) => api.get(`/themes/export/${id}`, { responseType: 'blob' }),

  // 评价相关
  getProductReviews: (productId, params) => api.get(`/reviews/products/${productId}/reviews`, { params }),
  getAllReviews: () => api.get('/reviews/reviews'),
  getReviews: (params) => api.get('/reviews/reviews', { params }), // 后台管理用，支持分页和筛选
  createReview: (productId, data) => api.post(`/reviews/products/${productId}/reviews`, data),
  likeReview: (reviewId) => api.post(`/reviews/reviews/${reviewId}/like`),
  updateReview: (reviewId, data) => api.put(`/reviews/reviews/${reviewId}`, data),
  deleteReview: (reviewId) => api.delete(`/reviews/reviews/${reviewId}`),
  
  // 收藏相关
  getFavorites: () => api.get('/favorites'),
  addFavorite: (productId) => api.post('/favorites', { product_id: productId }),
  removeFavorite: (id) => api.delete(`/favorites/${id}`),
  removeFavoriteByProduct: (productId) => api.delete(`/favorites/product/${productId}`),
  
  // 上传相关
  uploadFile: (file) => {
    const formData = new FormData();
    formData.append('file', file);
    return api.post('/uploads', formData, {
      baseURL: '', // 覆盖默认的baseURL，直接请求根路径下的/uploads
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    });
  },

  // 菜单管理相关
  getMenus: () => api.get('/menus'),
  createMenu: (data) => api.post('/menus', data),
  updateMenu: (id, data) => api.put(`/menus/${id}`, data),
  deleteMenu: (id) => api.delete(`/menus/${id}`),
  reorderMenus: (items) => api.post('/menus/reorder', { items }),

  // 广告管理相关
  getPublicAds: () => api.get('/ads/public'),
  getAllAds: (params) => api.get('/ads', { params }),
  createAd: (data) => api.post('/ads', data),
  updateAd: (id, data) => api.put(`/ads/${id}`, data),
  deleteAd: (id) => api.delete(`/ads/${id}`),

  // 推荐商品管理相关
  getNewArrivals: () => api.get('/products/new-arrivals'),
  getAllFeatured: () => api.get('/featured'),
  addFeatured: (data) => api.post('/featured', data),
  updateFeatured: (id, data) => api.put(`/featured/${id}`, data),
  deleteFeatured: (id) => api.delete(`/featured/${id}`),
  reorderFeatured: (items) => api.post('/featured/reorder', { items }),

  // Section (通用版块) 管理相关
  getSection: (code) => api.get(`/sections/${code}`),
  getAllSections: () => api.get('/sections'), // Admin
  createSection: (data) => api.post('/sections', data), // Admin
  updateSection: (id, data) => api.put(`/sections/${id}`, data), // Admin
  addSectionItem: (sectionId, data) => api.post(`/sections/${sectionId}/items`, data), // Admin
  updateSectionItem: (itemId, data) => api.put(`/sections/items/${itemId}`, data), // Admin
  deleteSectionItem: (itemId) => api.delete(`/sections/items/${itemId}`), // Admin

  // 邮箱配置相关
  getEmailConfig: () => api.get('/system/email-config'),
  updateEmailConfig: (data) => api.put('/system/email-config', data),
  getEmailTemplates: () => api.get('/system/email-templates'),
  createEmailTemplate: (data) => api.post('/system/email-templates', data),
  updateEmailTemplate: (id, data) => api.put(`/system/email-templates/${id}`, data),
  sendTestEmail: (email) => api.post('/system/email-test', { email }),
  
  // 网站基本配置相关
  getWebsiteConfig: () => api.get('/system/website-config'),
  updateWebsiteConfig: (data) => api.put('/system/website-config', data),
  getPublicConfig: () => api.get('/system/public-config'),
  
  // 快速链接相关
  getQuickLinks: () => api.get('/quick-links/'),
  getAdminQuickLinks: (params) => api.get('/quick-links/admin', { params }),
  createQuickLink: (data) => api.post('/quick-links', data),
  updateQuickLink: (id, data) => api.put(`/quick-links/${id}`, data),
  deleteQuickLink: (id) => api.delete(`/quick-links/${id}`),
  trackQuickLinkClick: (id) => api.post(`/quick-links/${id}/click`),

  // 自定义页面相关
  getPages: (params) => api.get('/pages/', { params }),
  getPageBySlug: (slug) => api.get(`/pages/${slug}`),
  createPage: (data) => api.post('/pages/', data),
  updatePage: (id, data) => api.put(`/pages/${id}`, data),
  deletePage: (id) => api.delete(`/pages/${id}`),

  // 验证码
  sendVerificationCode: (email) => api.post('/users/send-verification-code', { email }),

  // 购物车相关
  getCart: () => api.get('/cart'),
  addToCart: (data) => api.post('/cart/items', data),
  updateCartItem: (id, data) => api.put(`/cart/items/${id}`, data),
  removeCartItem: (id) => api.delete(`/cart/items/${id}`),
  clearCart: () => api.delete('/cart/clear'),
  
  // 购物车管理 (Admin)
  getAdminCarts: (params) => api.get('/cart/admin/carts', { params }),
  updateAdminCartItem: (id, data) => api.put(`/cart/admin/items/${id}`, data),
  deleteAdminCartItem: (id) => api.delete(`/cart/admin/items/${id}`),
  
  // 订单相关
  getOrders: (params) => api.get('/orders', { params }),
  getOrder: (id) => api.get(`/orders/${id}`),
  createOrder: (data) => api.post('/orders', data),
  updateOrder: (id, data) => api.put(`/orders/${id}/status`, data),
  deleteOrder: (id) => api.delete(`/orders/${id}`)
};
