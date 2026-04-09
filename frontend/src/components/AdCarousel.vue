<template>
  <div class="relative w-full h-64 md:h-96 rounded-xl overflow-hidden shadow-lg bg-gray-200 group">
    <!-- 默认广告 -->
    <div v-if="ads.length === 0" class="w-full h-full flex flex-col items-center justify-center bg-gray-100 text-gray-500">
      <svg class="w-16 h-16 mb-4 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z"></path>
      </svg>
      <p class="text-lg font-medium">暂无广告</p>
    </div>

    <!-- 只有一张广告 -->
    <div v-else-if="ads.length === 1" class="w-full h-full relative">
      <a :href="ads[0].link_url" class="block w-full h-full">
        <img :src="ads[0].image_url" :alt="ads[0].title" class="w-full h-full object-cover">
        <div class="absolute bottom-0 left-0 w-full bg-gradient-to-t from-black to-transparent p-6">
          <h2 class="text-white text-2xl font-bold">{{ ads[0].title }}</h2>
        </div>
      </a>
    </div>

    <!-- 轮播广告 -->
    <div 
        v-else 
        class="w-full h-full relative"
        @mouseenter="pauseAutoPlay"
        @mouseleave="startAutoPlay"
    >
      <div 
        class="flex transition-transform duration-500 ease-in-out h-full"
        :style="{ transform: `translateX(-${currentIndex * 100}%)` }"
      >
        <div 
            v-for="(ad, index) in ads" 
            :key="ad.id" 
            class="w-full h-full flex-shrink-0 relative"
        >
           <a :href="ad.link_url" class="block w-full h-full">
            <img :src="ad.image_url" :alt="ad.title" class="w-full h-full object-cover">
             <div class="absolute bottom-0 left-0 w-full bg-gradient-to-t from-black to-transparent p-6">
              <h2 class="text-white text-2xl font-bold">{{ ad.title }}</h2>
            </div>
           </a>
        </div>
      </div>

      <!-- 指示器 -->
      <div class="absolute bottom-4 left-0 right-0 flex justify-center space-x-2">
        <button 
            v-for="(ad, index) in ads" 
            :key="index"
            @click="currentIndex = index"
            class="w-3 h-3 rounded-full transition-all duration-300"
            :class="currentIndex === index ? 'bg-white w-6' : 'bg-white/50 hover:bg-white/80'"
        ></button>
      </div>

      <!-- 切换按钮 -->
      <button 
        @click="prev"
        class="absolute top-1/2 left-4 transform -translate-y-1/2 bg-black/30 hover:bg-black/50 text-white p-2 rounded-full opacity-0 group-hover:opacity-100 transition-opacity duration-300"
      >
        <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7"></path></svg>
      </button>
      <button 
        @click="next"
        class="absolute top-1/2 right-4 transform -translate-y-1/2 bg-black/30 hover:bg-black/50 text-white p-2 rounded-full opacity-0 group-hover:opacity-100 transition-opacity duration-300"
      >
        <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"></path></svg>
      </button>
    </div>
  </div>
</template>

<script>
export default {
  name: 'AdCarousel',
  props: {
    ads: {
      type: Array,
      default: () => []
    }
  },
  data() {
    return {
      currentIndex: 0,
      timer: null
    }
  },
  mounted() {
    if (this.ads.length > 1) {
      this.startAutoPlay()
    }
  },
  beforeUnmount() {
    this.pauseAutoPlay()
  },
  watch: {
    ads(newVal) {
      this.pauseAutoPlay()
      this.currentIndex = 0
      if (newVal.length > 1) {
        this.startAutoPlay()
      }
    }
  },
  methods: {
    startAutoPlay() {
      if (this.timer) return
      this.timer = setInterval(() => {
        this.next()
      }, 5000)
    },
    pauseAutoPlay() {
      if (this.timer) {
        clearInterval(this.timer)
        this.timer = null
      }
    },
    next() {
      this.currentIndex = (this.currentIndex + 1) % this.ads.length
    },
    prev() {
      this.currentIndex = (this.currentIndex - 1 + this.ads.length) % this.ads.length
    }
  }
}
</script>
