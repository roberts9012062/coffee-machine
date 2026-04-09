<template>
  <div v-if="totalPages > 1" class="flex items-center justify-between border-t border-border-light pt-4 mt-6">
    <!-- 左侧：每页显示数量选择 -->
    <div class="flex items-center space-x-2">
      <span class="text-sm text-muted">每页显示</span>
      <select
        :value="perPage"
        @change="$emit('update:perPage', parseInt($event.target.value)); $emit('change', 1)"
        class="px-3 py-1 border border-medium bg-input-bg text-title rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-primary"
      >
        <option v-for="size in pageSizes" :key="size" :value="size">{{ size }}</option>
      </select>
      <span class="text-sm text-muted">条记录，共 {{ total }} 条</span>
    </div>

    <!-- 右侧：分页控件 -->
    <nav class="flex items-center space-x-2" aria-label="分页导航">
      <!-- 首页按钮 -->
      <button
        @click="$emit('change', 1)"
        :disabled="currentPage === 1"
        class="px-3 py-1 border border-medium bg-container text-sm font-medium text-content rounded-md hover:bg-secondary-light disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
        title="首页"
      >
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 19l-7-7 7-7m8 14l-7-7 7-7"></path>
        </svg>
      </button>

      <!-- 上一页按钮 -->
      <button
        @click="$emit('change', currentPage - 1)"
        :disabled="currentPage === 1"
        class="px-3 py-1 border border-medium bg-container text-sm font-medium text-content rounded-md hover:bg-secondary-light disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
        title="上一页"
      >
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7"></path>
        </svg>
      </button>

      <!-- 页码按钮 -->
      <div class="flex items-center space-x-1">
        <template v-for="page in visiblePages" :key="page">
          <span v-if="page === '...'" class="px-2 text-muted">...</span>
          <button
            v-else
            @click="$emit('change', page)"
            :class="[
              'px-3 py-1 border text-sm font-medium rounded-md transition-colors',
              currentPage === page
                ? 'bg-primary text-white border-primary'
                : 'border-medium bg-container text-content hover:bg-secondary-light'
            ]"
          >
            {{ page }}
          </button>
        </template>
      </div>

      <!-- 下一页按钮 -->
      <button
        @click="$emit('change', currentPage + 1)"
        :disabled="currentPage === totalPages"
        class="px-3 py-1 border border-medium bg-container text-sm font-medium text-content rounded-md hover:bg-secondary-light disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
        title="下一页"
      >
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"></path>
        </svg>
      </button>

      <!-- 末页按钮 -->
      <button
        @click="$emit('change', totalPages)"
        :disabled="currentPage === totalPages"
        class="px-3 py-1 border border-medium bg-container text-sm font-medium text-content rounded-md hover:bg-secondary-light disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
        title="末页"
      >
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 5l7 7-7 7M5 5l7 7-7 7"></path>
        </svg>
      </button>

      <!-- 跳转到指定页 -->
      <div class="flex items-center ml-4 space-x-2">
        <span class="text-sm text-muted">跳转</span>
        <input
          type="number"
          :value="jumpToPage"
          @input="jumpToPage = $event.target.value"
          @keyup.enter="handleJumpTo"
          min="1"
          :max="totalPages"
          class="w-16 px-2 py-1 border border-medium bg-input-bg text-title rounded-md text-sm text-center focus:outline-none focus:ring-2 focus:ring-primary"
        />
        <button
          @click="handleJumpTo"
          class="px-3 py-1 bg-secondary text-sm font-medium rounded-md hover:bg-secondary-hover transition-colors text-white"
        >
          GO
        </button>
      </div>
    </nav>
  </div>
</template>

<script>
export default {
  name: 'Pagination',
  props: {
    currentPage: {
      type: Number,
      required: true,
      default: 1
    },
    totalPages: {
      type: Number,
      required: true,
      default: 1
    },
    total: {
      type: Number,
      required: true,
      default: 0
    },
    perPage: {
      type: Number,
      default: 10
    },
    pageSizes: {
      type: Array,
      default: () => [10, 20, 50, 100]
    },
    maxVisiblePages: {
      type: Number,
      default: 5
    }
  },
  emits: ['change', 'update:perPage'],
  data() {
    return {
      jumpToPage: this.currentPage
    };
  },
  computed: {
    visiblePages() {
      const pages = [];
      const total = this.totalPages;
      const current = this.currentPage;
      const max = this.maxVisiblePages;

      if (total <= max) {
        // 总页数少于最大显示数，显示所有页码
        for (let i = 1; i <= total; i++) {
          pages.push(i);
        }
      } else {
        // 总页数较多，智能显示
        const half = Math.floor(max / 2);
        let start = current - half;
        let end = current + half;

        if (start <= 1) {
          start = 1;
          end = max;
        }

        if (end >= total) {
          end = total;
          start = total - max + 1;
        }

        // 添加首页
        if (start > 1) {
          pages.push(1);
          if (start > 2) {
            pages.push('...');
          }
        }

        // 添加中间页码
        for (let i = start; i <= end; i++) {
          pages.push(i);
        }

        // 添加末页
        if (end < total) {
          if (end < total - 1) {
            pages.push('...');
          }
          pages.push(total);
        }
      }

      return pages;
    }
  },
  watch: {
    currentPage(newVal) {
      this.jumpToPage = newVal;
    }
  },
  methods: {
    handleJumpTo() {
      const page = parseInt(this.jumpToPage);
      if (page >= 1 && page <= this.totalPages) {
        this.$emit('change', page);
      } else {
        this.jumpToPage = this.currentPage;
      }
    }
  }
};
</script>
