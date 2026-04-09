<template>
  <div>
    <!-- 轮播图 -->
    <section class="mb-12">
      <AdCarousel :ads="ads" />
    </section>
    
    <!-- 热门推荐 -->
    <section class="mb-12">
      <div class="flex justify-between items-center mb-6">
        <h2 class="text-2xl font-bold">{{ featuredConfig.title }}</h2>
      </div>
      
      <!-- 加载中 -->
      <div v-if="loadingFeatured" class="flex justify-center items-center py-12">
        <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
      </div>
      
      <!-- 无数据 -->
      <div v-else-if="featuredProducts.length === 0" class="text-center py-12 text-gray-500">
        暂无推荐内容
      </div>

      <div v-else class="relative">
        <Swiper
          :modules="modules"
          :slides-per-view="1.2"
          :space-between="24"
          :navigation="true"
          :speed="500"
          :grabCursor="true"
          :breakpoints="{
            640: { slidesPerView: 2.2 },
            1024: { slidesPerView: 3.2 }
          }"
          class="group pb-4 home-swiper"
        >
          <SwiperSlide
            v-for="product in featuredProducts"
            :key="product.id"
            class="!w-auto"
          >
            <div
              class="min-w-[280px] w-[280px] bg-white rounded-lg shadow-sm border border-gray-100 hover:shadow-md transition-shadow duration-200"
            >
              <!-- 兼容自定义链接和商品路由 -->
              <component 
                :is="product.link_url ? 'a' : 'router-link'"
                :href="product.link_url"
                :to="!product.link_url ? `/product/${product.id}` : null" 
                class="block"
              >
                <div class="h-48 bg-gray-100 rounded-t-lg flex items-center justify-center overflow-hidden relative">
                  <img v-if="product.images && product.images.length > 0" :src="product.images[0]" :alt="product.name" class="object-cover w-full h-full hover:scale-105 transition-transform duration-300">
                  <div v-else class="text-gray-400">暂无图片</div>
                  <!-- 热门标签 -->
                  <div class="absolute top-2 left-2 bg-red-500 text-white text-xs px-2 py-1 rounded">HOT</div>
                </div>
                <div class="p-4">
                  <h3 class="text-lg font-medium mb-2 truncate" :title="product.name">{{ product.name }}</h3>
                  <div class="flex justify-between items-center mt-4">
                    <span class="text-xl font-bold text-primary">¥{{ product.price.toFixed(2) }}</span>
                    <button class="btn btn-sm btn-primary">立即购买</button>
                  </div>
                </div>
              </component>
            </div>
          </SwiperSlide>
        </Swiper>
      </div>
    </section>

    <!-- 新品上市 -->
    <section class="mb-12">
      <div class="flex justify-between items-center mb-6">
        <h2 class="text-2xl font-bold">新品上市</h2>
      </div>
      
      <!-- 加载中 -->
      <div v-if="loadingNew" class="flex justify-center items-center py-12">
        <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
      </div>
      
      <!-- 无数据 -->
      <div v-else-if="newArrivals.length === 0" class="text-center py-12 text-gray-500">
        暂无新品
      </div>

      <div v-else class="relative">
        <Swiper
          :modules="modules"
          :slides-per-view="1.2"
          :space-between="24"
          :navigation="true"
          :speed="500"
          :grabCursor="true"
          :breakpoints="{
            640: { slidesPerView: 2.2 },
            1024: { slidesPerView: 3.2 }
          }"
          class="group pb-4 home-swiper"
        >
          <SwiperSlide
            v-for="product in newArrivals"
            :key="product.id"
            class="!w-auto"
          >
            <div
              class="min-w-[280px] w-[280px] bg-white rounded-lg shadow-sm border border-gray-100 hover:shadow-md transition-shadow duration-200"
            >
              <router-link :to="`/product/${product.id}`" class="block">
                <div class="h-48 bg-gray-100 rounded-t-lg flex items-center justify-center overflow-hidden relative">
                  <img v-if="product.images && product.images.length > 0" :src="product.images[0]" :alt="product.name" class="object-cover w-full h-full hover:scale-105 transition-transform duration-300">
                  <div v-else class="text-gray-400">暂无图片</div>
                  <!-- 新品标签 -->
                  <div class="absolute top-2 left-2 bg-green-500 text-white text-xs px-2 py-1 rounded">NEW</div>
                </div>
                <div class="p-4">
                  <h3 class="text-lg font-medium mb-2 truncate" :title="product.name">{{ product.name }}</h3>
                  <div class="flex justify-between items-center mt-4">
                    <span class="text-xl font-bold text-primary">¥{{ product.price.toFixed(2) }}</span>
                    <button class="btn btn-sm btn-primary">立即购买</button>
                  </div>
                </div>
              </router-link>
            </div>
          </SwiperSlide>
        </Swiper>
      </div>
    </section>
    
    <!-- 品牌介绍 -->
    <section class="mb-12 bg-gray-50 py-10 rounded-lg">
      <div class="container mx-auto px-4">
        <h2 class="text-2xl font-bold mb-6 text-center">品牌介绍</h2>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
          <div class="text-center">
            <div class="w-16 h-16 bg-primary rounded-full flex items-center justify-center mx-auto mb-4">
              <svg class="w-8 h-8 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19.428 15.428a2 2 0 00-1.022-.547l-2.387-.477a6 6 0 00-3.86.517l-.318.158a6 6 0 01-3.86.517L6.05 15.21a2 2 0 00-1.806.547M8 4h8l-1 1v5.172a2 2 0 00.586 1.414l5 5c1.26 1.26.367 3.414-1.415 3.414H4.828c-1.782 0-2.674-2.154-1.414-3.414l5-5A2 2 0 009 10.172V5L8 4z"></path>
              </svg>
            </div>
            <h3 class="text-lg font-medium mb-2">优质品牌</h3>
            <p class="text-gray-600">我们只销售来自全球知名品牌的优质咖啡机，确保产品质量和性能。</p>
          </div>
          
          <div class="text-center">
            <div class="w-16 h-16 bg-primary rounded-full flex items-center justify-center mx-auto mb-4">
              <svg class="w-8 h-8 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path>
              </svg>
            </div>
            <h3 class="text-lg font-medium mb-2">专业服务</h3>
            <p class="text-gray-600">我们提供专业的售前咨询和售后服务，为您的购物体验保驾护航。</p>
          </div>
          
          <div class="text-center">
            <div class="w-16 h-16 bg-primary rounded-full flex items-center justify-center mx-auto mb-4">
              <svg class="w-8 h-8 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8c-1.657 0-3 .895-3 2s1.343 2 3 2 3 .895 3 2-1.343 2-3 2m0-8c1.11 0 2.08.402 2.599 1M12 8V7m0 1v8m0 0v1m0-1c-1.11 0-2.08-.402-2.599-1M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path>
              </svg>
            </div>
            <h3 class="text-lg font-medium mb-2">品质保证</h3>
            <p class="text-gray-600">所有商品均享有质保服务，让您购买无忧。</p>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script>
import { apiService } from '../services/api';
import AdCarousel from '../components/AdCarousel.vue';
import { Swiper, SwiperSlide } from 'swiper/vue';
import { Navigation } from 'swiper/modules';
import 'swiper/css';
import 'swiper/css/navigation';

export default {
  name: 'HomePage',
  components: { AdCarousel, Swiper, SwiperSlide },
  setup() {
    return {
      modules: [Navigation]
    }
  },
  data() {
    return {
      featuredProducts: [],
      newArrivals: [],
      ads: [],
      featuredConfig: { title: '热门推荐' },
      loadingFeatured: false,
      loadingNew: false
    }
  },
  mounted() {
    this.fetchFeaturedProducts()
    this.fetchNewArrivals()
    this.fetchAds()
    
    // 定期轮询推荐数据 (每30秒)
    this.pollInterval = setInterval(() => {
        this.fetchFeaturedProducts(true);
    }, 30000);
  },
  beforeUnmount() {
    if (this.pollInterval) {
        clearInterval(this.pollInterval);
    }
  },
  methods: {
    async fetchAds() {
      try {
        const response = await apiService.getPublicAds();
        this.ads = response.ads || [];
      } catch (error) {
        console.error('Failed to fetch ads:', error);
      }
    },
    async fetchFeaturedProducts(isPoll = false) {
      if (!isPoll) this.loadingFeatured = true;
      try {
        // 使用新的通用 Section 接口获取 "hot_recommendation"
        // 缓存策略: 优先读取本地缓存
        const CACHE_KEY = 'section_hot_recommendation';
        const cached = localStorage.getItem(CACHE_KEY);
        const CACHE_DURATION = 1000 * 60 * 5; // 5分钟 (缩短缓存时间以配合轮询)

        let shouldUseCache = false;
        // 如果不是轮询且有有效缓存，使用缓存
        if (!isPoll && cached) {
            try {
                const parsed = JSON.parse(cached);
                if (Date.now() - parsed.timestamp < CACHE_DURATION) {
                    this.featuredProducts = parsed.data;
                    this.featuredConfig = parsed.config;
                    shouldUseCache = true;
                    // 即便用了缓存，后台也静默更新一次
                    this.fetchFeaturedProducts(true); 
                }
            } catch(e) { console.error(e) }
        }

        if (!shouldUseCache || isPoll) {
            const response = await apiService.getSection('hot_recommendation');
            // 数据转换: 将 section items 转换为 product 格式，同时保留 override 信息
            const items = response.section.items || [];
            this.featuredProducts = items.map(item => {
                // 如果有关联商品，使用商品信息，但允许 item 字段覆盖
                const product = item.product || {};
                return {
                    ...product,
                    id: product.id || item.id, // 注意ID处理，如果是纯链接可能没有product_id
                    name: item.title || product.name,
                    images: item.image_url ? [item.image_url] : (product.images || []),
                    price: product.price || 0,
                    link_url: item.link_url // 保留自定义链接
                };
            });
            this.featuredConfig = {
                title: response.section.title,
                limit: response.section.display_limit,
                template: response.section.template_type
            };
            
            // 更新缓存
            localStorage.setItem(CACHE_KEY, JSON.stringify({
                data: this.featuredProducts,
                config: this.featuredConfig,
                timestamp: Date.now()
            }));
        }
      } catch (error) {
        if (!isPoll) console.error('Failed to fetch featured products:', error);
        // 如果网络错误且本地有缓存，尝试使用旧缓存
        if (!isPoll && !this.featuredProducts.length) {
             const cached = localStorage.getItem('section_hot_recommendation');
             if (cached) {
                 try {
                     const parsed = JSON.parse(cached);
                     this.featuredProducts = parsed.data;
                     this.featuredConfig = parsed.config;
                     console.log('Using expired cache due to network error');
                 } catch(e) {}
             }
        }
      } finally {
        if (!isPoll) this.loadingFeatured = false;
      }
    },
    async fetchNewArrivals() {
        this.loadingNew = true;
        try {
            const response = await apiService.getNewArrivals();
            this.newArrivals = response.products || [];
        } catch (error) {
            console.error('Failed to fetch new arrivals:', error);
        } finally {
            this.loadingNew = false;
        }
    },
    animateScroll(container, delta, duration = 450) {
        if (!container) return;

        const start = container.scrollLeft;
        const maxScroll = container.scrollWidth - container.clientWidth;
        const target = Math.min(maxScroll, Math.max(0, start + delta));
        const distance = target - start;
        if (distance === 0) return;

        const startTime = performance.now();
        const easeOutCubic = (t) => 1 - Math.pow(1 - t, 3);

        const step = (now) => {
            const elapsed = now - startTime;
            const progress = Math.min(elapsed / duration, 1);
            const eased = easeOutCubic(progress);
            container.scrollLeft = start + distance * eased;
            if (progress < 1) {
                requestAnimationFrame(step);
            }
        };

        requestAnimationFrame(step);
    },
    scrollLeft(type) {
        const container = type === 'featured' ? this.$refs.featuredScrollContainer : this.$refs.newScrollContainer;
        if (container) {
            const delta = -Math.max(container.clientWidth * 0.8, 280);
            this.animateScroll(container, delta);
        }
    },
    scrollRight(type) {
        const container = type === 'featured' ? this.$refs.featuredScrollContainer : this.$refs.newScrollContainer;
        if (container) {
            const delta = Math.max(container.clientWidth * 0.8, 280);
            this.animateScroll(container, delta);
        }
    }
  }
}
</script>
