<template>
  <div>
    <!-- 加载中 -->
    <div v-if="loading" class="flex justify-center items-center h-64">
      <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
    </div>

    <!-- 错误提示 -->
    <div v-else-if="error" class="text-center py-12">
      <div class="text-red-500 mb-4">{{ error }}</div>
      <button @click="fetchProductDetail(productId)" class="btn btn-primary">重试</button>
    </div>

    <div v-else-if="product" class="grid grid-cols-1 md:grid-cols-2 gap-8">
    <!-- 商品图片 -->
    <div>
      <div class="bg-white rounded-lg shadow-md p-4">
        <!-- 主轮播区 -->
        <div 
          class="h-80 relative bg-gray-100 rounded-lg overflow-hidden mb-4 group"
          @mouseenter="stopAutoPlay"
          @mouseleave="startAutoPlay"
          @touchstart="stopAutoPlay" 
          @touchend="startAutoPlay"
        >
          <!-- 有图片的情况 -->
          <template v-if="product.images && product.images.length > 0">
            <div 
              v-for="(image, index) in product.images" 
              :key="index"
              class="absolute inset-0 w-full h-full transition-opacity duration-500 ease-in-out flex items-center justify-center bg-white"
              :class="{ 'opacity-100 z-10': currentImageIndex === index, 'opacity-0 z-0': currentImageIndex !== index }"
            >
              <img 
                :src="image" 
                :alt="`${product.name} - 图片 ${index + 1}`" 
                class="w-full h-full object-contain"
                loading="lazy"
              >
            </div>
          </template>
          <!-- 无图片的情况 -->
          <div v-else class="flex items-center justify-center w-full h-full text-gray-400">
            暂无图片
          </div>
        </div>

        <!-- 缩略图导航区 -->
        <div 
          v-if="product.images && product.images.length > 1" 
          class="flex space-x-2 overflow-x-auto pb-2 scrollbar-thin scrollbar-thumb-gray-300"
          @mouseenter="stopAutoPlay"
          @mouseleave="startAutoPlay"
          @touchstart="stopAutoPlay" 
          @touchend="startAutoPlay"
        >
          <div 
            v-for="(image, index) in product.images" 
            :key="index"
            @mouseenter="setImage(index)"
            @click="setImage(index)"
            class="flex-shrink-0 w-16 h-16 rounded-md cursor-pointer border-2 transition-all duration-200 overflow-hidden"
            :class="currentImageIndex === index ? 'border-primary ring-2 ring-primary ring-opacity-50' : 'border-transparent hover:border-gray-300'"
          >
            <img 
              :src="image" 
              :alt="`${product.name} 缩略图 ${index + 1}`" 
              class="w-full h-full object-cover"
              loading="lazy"
            >
          </div>
        </div>
      </div>
    </div>
    
    <!-- 商品信息 -->
    <div>
      <h1 class="text-2xl font-bold mb-2">{{ product.name }}</h1>
      <div class="flex items-center mb-4">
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
        <span class="ml-2 text-gray-500">{{ product.rating }} ({{ product.review_count }} 条评价)</span>
      </div>
      
      <div class="text-3xl font-bold text-primary mb-6">¥{{ product.price.toFixed(2) }}</div>
      
      <div class="bg-gray-50 p-4 rounded-lg mb-6">
        <h3 class="text-lg font-medium mb-3">商品信息</h3>
        <div class="grid grid-cols-2 gap-3">
          <div>
            <span class="text-gray-600">品牌:</span>
            <span class="ml-2 font-medium">{{ product.brand }}</span>
          </div>
          <div>
            <span class="text-gray-600">型号:</span>
            <span class="ml-2 font-medium">{{ product.model }}</span>
          </div>
          <div>
            <span class="text-gray-600">颜色:</span>
            <span class="ml-2 font-medium">{{ product.color }}</span>
          </div>
          <div>
            <span class="text-gray-600">库存:</span>
            <span class="ml-2 font-medium">{{ product.stock }} 件</span>
          </div>
        </div>
      </div>
      
      <div class="mb-6">
        <h3 class="text-lg font-medium mb-3">商品描述</h3>
        <div class="text-gray-700 w-e-text" v-html="product.description || '暂无描述'" style="padding: 0;"></div>
      </div>
      
      <div class="mb-6" v-if="product.features && product.features.length > 0">
        <h3 class="text-lg font-medium mb-3">主要特点</h3>
        <ul class="list-disc pl-5 space-y-1">
          <li v-for="(feature, index) in product.features" :key="index" class="text-gray-700">
            {{ feature }}
          </li>
        </ul>
      </div>
      
      <!-- 购买选项 -->
      <div class="flex flex-col sm:flex-row space-y-4 sm:space-y-0 sm:space-x-4">
        <div class="flex items-center space-x-4">
          <button class="px-4 py-2 border border-gray-300 rounded-md hover:bg-gray-50" @click="decreaseQuantity">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M18 12H6"></path>
            </svg>
          </button>
          <span class="text-xl font-medium">{{ quantity }}</span>
          <button class="px-4 py-2 border border-gray-300 rounded-md hover:bg-gray-50" @click="increaseQuantity">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6v6m0 0v6m0-6h6m-6 0H6"></path>
            </svg>
          </button>
        </div>
        <div class="flex-1">
          <button class="w-full btn btn-primary" @click="addToCart">
            加入购物车
          </button>
        </div>
        <div class="flex-1">
          <button class="w-full btn btn-secondary" @click="buyNow">
            立即购买
          </button>
        </div>
      </div>
      
      <!-- 收藏按钮 -->
      <div class="mt-4">
        <button class="w-full py-2 px-4 border border-gray-300 rounded-md hover:bg-gray-50 flex items-center justify-center space-x-2">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"></path>
          </svg>
          <span>收藏商品</span>
        </button>
      </div>
    </div>
    
    <!-- 商品评价 -->
    <div class="md:col-span-2 mt-12">
      <h2 class="text-2xl font-bold mb-6">用户评价</h2>
      
      <div class="bg-white rounded-lg shadow-md p-6">
        <!-- 评价概览 -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-8 mb-8 border-b pb-8">
          <div class="text-center md:border-r md:pr-8 flex flex-col justify-center">
            <div class="text-5xl font-bold text-primary mb-2">{{ reviewsSummary.average }}</div>
            <div class="flex justify-center mb-2 text-yellow-500">
               <svg v-for="i in 5" :key="i" class="w-5 h-5" :class="i <= Math.round(reviewsSummary.average) ? 'text-yellow-500' : 'text-gray-300'" fill="currentColor" viewBox="0 0 20 20"><path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z"></path></svg>
            </div>
            <div class="text-gray-500">{{ reviewsSummary.total }} 条评价</div>
          </div>
          
          <div class="space-y-2 flex flex-col justify-center">
            <div v-for="star in [5, 4, 3, 2, 1]" :key="star" class="flex items-center">
              <span class="text-gray-600 w-8 text-right mr-2">{{ star }} 星</span>
              <div class="flex-1 bg-gray-200 rounded-full h-2">
                <div class="bg-yellow-500 h-2 rounded-full" :style="`width: ${reviewsSummary.total > 0 ? (reviewsSummary.distribution[star] / reviewsSummary.total * 100) : 0}%`"></div>
              </div>
              <span class="text-gray-500 text-sm ml-2 w-10">{{ reviewsSummary.distribution[star] }}</span>
            </div>
          </div>
          
          <div class="flex flex-col justify-center space-y-3 md:pl-8">
            <h3 class="font-medium">分享你的体验</h3>
            <p class="text-gray-500 text-sm">购买过此商品？写下你的评价帮助其他用户。</p>
            <button class="btn btn-primary w-full" @click="openReviewModal">撰写评价</button>
          </div>
        </div>

        <!-- 筛选排序 -->
        <div class="flex flex-col sm:flex-row justify-between items-center mb-6 space-y-4 sm:space-y-0">
          <div class="flex space-x-2">
            <button 
              @click="reviewFilter.sort = 'newest'" 
              class="px-3 py-1.5 rounded-full text-sm font-medium transition-colors"
              :class="reviewFilter.sort === 'newest' ? 'bg-primary text-white' : 'bg-gray-100 text-gray-700 hover:bg-gray-200'"
            >最新评价</button>
            <button 
              @click="reviewFilter.sort = 'rating_desc'" 
              class="px-3 py-1.5 rounded-full text-sm font-medium transition-colors"
              :class="reviewFilter.sort === 'rating_desc' ? 'bg-primary text-white' : 'bg-gray-100 text-gray-700 hover:bg-gray-200'"
            >评分最高</button>
          </div>
          
          <label class="flex items-center cursor-pointer text-sm text-gray-700 select-none">
            <input type="checkbox" v-model="reviewFilter.hasImage" class="mr-2 h-4 w-4 text-primary focus:ring-primary border-gray-300 rounded">
            只看带图评价
          </label>
        </div>

        <!-- 评价列表 -->
        <div class="space-y-6">
          <div v-if="reviewLoading && reviews.length === 0" class="text-center py-12">
             <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-primary mx-auto"></div>
             <p class="mt-2 text-gray-500">加载评价中...</p>
          </div>
          
          <div v-else-if="reviews.length === 0" class="text-center py-12 text-gray-500">
             暂无相关评价
          </div>

          <div v-for="review in reviews" :key="review.id" class="border-b pb-6 last:border-0">
            <div class="flex items-start">
              <img :src="review.user?.avatar || `https://ui-avatars.com/api/?name=${review.user?.username || 'User'}&background=random`" class="w-10 h-10 rounded-full object-cover mr-4">
              <div class="flex-1">
                <div class="flex justify-between items-start">
                  <div>
                    <div class="font-medium text-gray-900 truncate max-w-[150px]" :title="review.user?.username || '匿名用户'">{{ review.user?.username || '匿名用户' }}</div>
                    <div class="flex items-center mt-0.5">
                       <div class="flex text-yellow-500 mr-2">
                         <svg v-for="i in 5" :key="i" class="w-3.5 h-3.5" :class="i <= review.rating ? 'text-yellow-500' : 'text-gray-300'" fill="currentColor" viewBox="0 0 20 20"><path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z"></path></svg>
                       </div>
                    </div>
                  </div>
                  <div class="text-sm text-gray-400">{{ formatDate(review.created_at) }}</div>
                </div>
                
                <div class="mt-2 text-gray-700 whitespace-pre-wrap">{{ review.comment }}</div>
                
                <div v-if="review.images && review.images.length > 0" class="mt-3 flex flex-wrap gap-2">
                  <img 
                    v-for="(img, idx) in review.images" 
                    :key="idx" 
                    :src="img" 
                    class="w-20 h-20 object-cover rounded cursor-zoom-in hover:opacity-90 transition-opacity"
                    @click="openImagePreview(img)"
                    loading="lazy"
                  >
                </div>
                
                <div class="mt-3 flex items-center justify-between">
                  <div class="text-xs text-gray-400">
                    购买型号: {{ product.model }} &nbsp; 颜色: {{ product.color }}
                  </div>
                  <button 
                    @click="toggleLike(review)"
                    class="flex items-center space-x-1 text-sm transition-colors"
                    :class="review.is_liked ? 'text-primary font-medium' : 'text-gray-500 hover:text-primary'"
                  >
                    <svg class="w-4 h-4" :fill="review.is_liked ? 'currentColor' : 'none'" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14 10h4.764a2 2 0 011.789 2.894l-3.5 7A2 2 0 0115.263 21h-4.017c-.163 0-.326-.02-.485-.06L7 20m7-10V5a2 2 0 00-2-2h-.095c-.5 0-.905.405-.905.905 0 .714-.211 1.412-.608 2.006L7 11v9m7-10h-2M7 20H5a2 2 0 01-2-2v-6a2 2 0 012-2h2.5"></path></svg>
                    <span>{{ review.is_liked ? '已赞' : '点赞' }} {{ review.likes_count > 0 ? `(${review.likes_count})` : '' }}</span>
                  </button>
                </div>
              </div>
            </div>
          </div>
          
          <div v-if="hasMoreReviews" class="text-center pt-4">
             <button 
               @click="fetchReviews(false)" 
               class="btn btn-outline-primary px-8 py-2 rounded-full"
               :disabled="reviewLoading"
             >
               {{ reviewLoading ? '加载中...' : '加载更多评价' }}
             </button>
          </div>
        </div>
      </div>
      
      <!-- Image Lightbox -->
      <div v-if="previewImage" class="fixed inset-0 z-50 flex items-center justify-center bg-black bg-opacity-90 p-4" @click="closeImagePreview">
         <img :src="previewImage" class="max-w-full max-h-full object-contain" @click.stop>
         <button class="absolute top-4 right-4 text-white hover:text-gray-300" @click="closeImagePreview">
            <svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path></svg>
         </button>
      </div>
    </div>
    
    <!-- Success Modal -->
    <transition enter-active-class="transition ease-out duration-300" enter-from-class="opacity-0" enter-to-class="opacity-100" leave-active-class="transition ease-in duration-300" leave-from-class="opacity-100" leave-to-class="opacity-0">
      <div v-if="showAddToCartSuccess" class="fixed inset-0 z-50 flex items-center justify-center pointer-events-none">
        <div class="bg-black bg-opacity-50 absolute inset-0"></div>
        <div class="bg-white dark:bg-gray-800 rounded-lg shadow-xl p-6 flex flex-col items-center transform transition-all relative z-10 min-w-[300px]">
          <div class="w-12 h-12 rounded-full bg-green-100 flex items-center justify-center mb-4">
            <svg class="w-6 h-6 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"></path></svg>
          </div>
          <h3 class="text-lg font-medium text-gray-900 dark:text-white mb-2">已加入购物车</h3>
          <div class="flex items-center space-x-3 bg-gray-50 dark:bg-gray-700 p-2 rounded-lg w-full mb-4">
            <img :src="product?.images?.[0]" class="w-12 h-12 object-cover rounded">
            <div class="flex-1 min-w-0 text-left">
              <div class="text-sm font-medium text-gray-900 dark:text-white truncate">{{ product?.name }}</div>
              <div class="text-xs text-gray-500 dark:text-gray-400">数量: {{ quantity }}</div>
            </div>
          </div>
        </div>
      </div>
    </transition>

    <!-- 评价模态框 -->
    <div v-if="showReviewModal" class="fixed inset-0 z-50 overflow-y-auto" aria-labelledby="modal-title" role="dialog" aria-modal="true">
      <div class="flex items-end justify-center min-h-screen pt-4 px-4 pb-20 text-center sm:block sm:p-0">
        <!-- 背景遮罩 -->
        <div class="fixed inset-0 bg-gray-500 bg-opacity-75 transition-opacity" aria-hidden="true" @click="closeReviewModal"></div>

        <span class="hidden sm:inline-block sm:align-middle sm:h-screen" aria-hidden="true">&#8203;</span>

        <!-- 模态框内容 -->
        <div class="inline-block align-bottom bg-white rounded-lg text-left overflow-hidden shadow-xl transform transition-all sm:my-8 sm:align-middle sm:max-w-lg w-full">
          <div class="bg-white px-4 pt-5 pb-4 sm:p-6 sm:pb-4">
            <div class="sm:flex sm:items-start">
              <div class="mt-3 text-center sm:mt-0 sm:ml-4 sm:text-left w-full">
                <h3 class="text-lg leading-6 font-medium text-gray-900 mb-4" id="modal-title">
                  评价商品
                </h3>
                
                <!-- 商品简略信息 -->
                <div class="flex items-center mb-4 p-2 bg-gray-50 rounded">
                  <img :src="product.images[0]" class="w-12 h-12 object-cover rounded mr-3">
                  <span class="text-sm font-medium text-gray-700">{{ product.name }}</span>
                </div>

                <!-- 评分 -->
                <div class="mb-4">
                  <label class="block text-sm font-medium text-gray-700 mb-1">评分</label>
                  <div class="flex items-center space-x-1 cursor-pointer">
                    <svg 
                      v-for="i in 5" 
                      :key="i" 
                      @click="setRating(i)"
                      class="w-8 h-8 transition-colors duration-200"
                      :class="i <= reviewForm.rating ? 'text-yellow-400' : 'text-gray-300 hover:text-yellow-200'"
                      fill="currentColor" 
                      viewBox="0 0 20 20"
                    >
                      <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z"></path>
                    </svg>
                  </div>
                </div>

                <!-- 评价内容 -->
                <div class="mb-4">
                  <label class="block text-sm font-medium text-gray-700 mb-1">评价内容</label>
                  <textarea 
                    v-model="reviewForm.comment"
                    rows="4" 
                    class="shadow-sm focus:ring-primary focus:border-primary block w-full sm:text-sm border-gray-300 rounded-md p-2 border" 
                    placeholder="分享您的使用体验..."
                  ></textarea>
                </div>

                <!-- 图片上传 -->
                <div class="mb-4">
                  <label class="block text-sm font-medium text-gray-700 mb-1">添加图片（可选）</label>
                  <div class="flex flex-wrap gap-2">
                    <div v-for="(img, idx) in reviewForm.images" :key="idx" class="relative w-16 h-16">
                      <img :src="img" class="w-full h-full object-cover rounded">
                      <button 
                        @click="removeReviewImage(idx)"
                        class="absolute -top-2 -right-2 bg-red-500 text-white rounded-full p-0.5 hover:bg-red-600"
                      >
                        <svg class="w-3 h-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path></svg>
                      </button>
                    </div>
                    <label class="w-16 h-16 flex items-center justify-center border-2 border-dashed border-gray-300 rounded cursor-pointer hover:border-primary text-gray-400 hover:text-primary transition-colors">
                      <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"></path></svg>
                      <input type="file" class="hidden" accept="image/*" @change="handleReviewImageUpload">
                    </label>
                  </div>
                </div>
              </div>
            </div>
          </div>
          <div class="bg-gray-50 px-4 py-3 sm:px-6 sm:flex sm:flex-row-reverse">
            <button 
              type="button" 
              class="w-full inline-flex justify-center rounded-md border border-transparent shadow-sm px-4 py-2 bg-primary text-base font-medium text-white hover:bg-primary-dark focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary sm:ml-3 sm:w-auto sm:text-sm disabled:opacity-50"
              @click="submitReview"
              :disabled="submittingReview"
            >
              {{ submittingReview ? '提交中...' : '提交评价' }}
            </button>
            <button 
              type="button" 
              class="mt-3 w-full inline-flex justify-center rounded-md border border-gray-300 shadow-sm px-4 py-2 bg-white text-base font-medium text-gray-700 hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary sm:mt-0 sm:ml-3 sm:w-auto sm:text-sm"
              @click="closeReviewModal"
            >
              取消
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
  </div>
</template>

<script>
import { apiService } from '../services/api';
import { useRoute } from 'vue-router';
import '@wangeditor/editor/dist/css/style.css';

export default {
  name: 'ProductDetailPage',
  data() {
    return {
      product: null,
      quantity: 1,
      loading: true,
      error: null,
      currentImageIndex: 0,
      autoPlayTimer: null,
      showReviewModal: false,
      reviewForm: {
        rating: 5,
        comment: '',
        images: []
      },
      submittingReview: false,
      // 评价模块数据
      reviews: [],
      reviewsSummary: {
        total: 0,
        average: 0,
        distribution: {1:0, 2:0, 3:0, 4:0, 5:0}
      },
      reviewFilter: {
        sort: 'newest', // newest, rating_desc
        hasImage: false
      },
      reviewPage: 1,
      reviewLoading: false,
      hasMoreReviews: false,
      previewImage: null, // For lightbox
      showAddToCartSuccess: false,
    }
  },
  computed: {
    productId() {
      return this.$route.params.id;
    }
  },
  watch: {
    productId: {
      immediate: true,
      handler(newId) {
        if (newId) {
          this.fetchProductDetail(newId);
          this.fetchReviews(true);
        }
      }
    },
    'reviewFilter.sort'() {
      this.fetchReviews(true);
    },
    'reviewFilter.hasImage'() {
      this.fetchReviews(true);
    }
  },
  beforeUnmount() {
    this.stopAutoPlay();
  },
  methods: {
    async fetchProductDetail(id) {
      this.stopAutoPlay(); // 切换商品前先停止之前的定时器
      this.loading = true;
      this.error = null;
      this.currentImageIndex = 0; // 重置图片索引
      try {
        const response = await apiService.getProduct(id);
        this.product = response.product;
        // 如果有多张图片，启动自动轮播
        if (this.product && this.product.images && this.product.images.length > 1) {
          this.startAutoPlay();
        }
      } catch (err) {
        console.error('Failed to fetch product detail:', err);
        this.error = '获取商品详情失败，请稍后重试';
      } finally {
        this.loading = false;
      }
    },
    startAutoPlay() {
      if (this.autoPlayTimer) return;
      this.autoPlayTimer = setInterval(() => {
        this.nextImage();
      }, 2000);
    },
    stopAutoPlay() {
      if (this.autoPlayTimer) {
        clearInterval(this.autoPlayTimer);
        this.autoPlayTimer = null;
      }
    },
    nextImage() {
      if (!this.product || !this.product.images || this.product.images.length <= 1) return;
      this.currentImageIndex = (this.currentImageIndex + 1) % this.product.images.length;
    },
    setImage(index) {
      this.currentImageIndex = index;
    },
    increaseQuantity() {
      if (this.product && this.quantity < this.product.stock) {
        this.quantity++
      }
    },
    decreaseQuantity() {
      if (this.quantity > 1) {
        this.quantity--
      }
    },
    async addToCart() {
      const token = localStorage.getItem('access_token');
      if (!token) {
        alert('请先登录');
        this.$router.push('/login');
        return;
      }

      if (this.product.stock < this.quantity) {
        alert('库存不足');
        return;
      }

      try {
        const startTime = Date.now();
        const response = await Promise.race([
          apiService.addToCart({
            product_id: this.product.id,
            quantity: this.quantity
          }),
          new Promise((_, reject) => setTimeout(() => reject(new Error('timeout')), 3000))
        ]);

        const delay = Math.max(0, 200 - (Date.now() - startTime));
        setTimeout(() => {
          this.showCartSuccessModal();
          this.updateCartCount(); // Notify header to update cart count
        }, delay);

      } catch (error) {
        console.error('Failed to add to cart:', error);
        if (error.message === 'timeout') {
          alert('网络连接超时，请重试');
        } else {
          alert(error.response?.data?.message || '加入购物车失败');
        }
      }
    },
    showCartSuccessModal() {
      // Create modal element dynamically or use data property
      // For better animation control and DOM manipulation, let's use a data property
      this.showAddToCartSuccess = true;
      setTimeout(() => {
        this.showAddToCartSuccess = false;
      }, 3000);
    },
    updateCartCount() {
      // Emit event or use store to update header cart count
      // For now, let's assume we dispatch a custom event that Header.vue listens to
      window.dispatchEvent(new CustomEvent('cart-updated'));
    },
    buyNow() {
      // 跳转到购买页面，并携带商品信息
      this.$router.push({
        path: '/purchase',
        query: {
          productId: this.product.id,
          quantity: this.quantity
        }
      })
    },
    openReviewModal() {
      // 检查用户是否登录
      const token = localStorage.getItem('access_token');
      if (!token) {
        alert('请先登录后再评价');
        this.$router.push('/login');
        return;
      }
      this.reviewForm = {
        rating: 5,
        comment: '',
        images: []
      };
      this.showReviewModal = true;
    },
    closeReviewModal() {
      this.showReviewModal = false;
    },
    setRating(rating) {
      this.reviewForm.rating = rating;
    },
    async handleReviewImageUpload(event) {
      const file = event.target.files[0];
      if (!file) return;
      
      try {
        const response = await apiService.uploadFile(file);
        this.reviewForm.images.push(response.url);
      } catch (error) {
        console.error('图片上传失败:', error);
        alert('图片上传失败，请重试');
      }
    },
    removeReviewImage(index) {
      this.reviewForm.images.splice(index, 1);
    },
    async submitReview() {
      if (this.reviewForm.rating === 0) {
        alert('请选择评分星级');
        return;
      }
      
      this.submittingReview = true;
      try {
        await apiService.createReview(this.product.id, {
          rating: this.reviewForm.rating,
          comment: this.reviewForm.comment,
          images: this.reviewForm.images
        });
        
        alert('评价提交成功');
        this.closeReviewModal();
        // 重新获取商品详情和评价列表
        this.fetchProductDetail(this.product.id);
        this.fetchReviews(true);
      } catch (error) {
        console.error('评价提交失败:', error);
        alert('评价提交失败，请稍后重试');
      } finally {
        this.submittingReview = false;
      }
    },
    async fetchReviews(reset = false) {
      if (reset) {
        this.reviewPage = 1;
        this.reviews = [];
      }
      this.reviewLoading = true;
      try {
        const params = {
          page: this.reviewPage,
          per_page: 5,
          sort: this.reviewFilter.sort,
          has_image: this.reviewFilter.hasImage
        };
        const response = await apiService.getProductReviews(this.productId, params);
        
        if (reset) {
          this.reviews = response.reviews;
        } else {
          this.reviews = [...this.reviews, ...response.reviews];
        }
        
        this.reviewsSummary = response.summary;
        
        // Update pagination
        if (response.pagination.page < response.pagination.pages) {
            this.hasMoreReviews = true;
            this.reviewPage = response.pagination.page + 1;
        } else {
            this.hasMoreReviews = false;
        }
      } catch (error) {
        console.error('获取评价失败', error);
      } finally {
        this.reviewLoading = false;
      }
    },
    async toggleLike(review) {
      const token = localStorage.getItem('access_token');
      if (!token) {
        alert('请先登录');
        return;
      }
      try {
        const response = await apiService.likeReview(review.id);
        review.is_liked = response.action === 'liked';
        review.likes_count = response.likes_count;
      } catch (error) {
        console.error('操作失败', error);
      }
    },
    formatDate(isoString) {
      if (!isoString) return '';
      return new Date(isoString).toLocaleDateString() + ' ' + new Date(isoString).toLocaleTimeString().slice(0,5);
    },
    openImagePreview(url) {
      this.previewImage = url;
    },
    closeImagePreview() {
      this.previewImage = null;
    }
  }
}
</script>
