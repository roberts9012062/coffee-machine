<template>
  <Transition name="slide-fade">
    <div v-if="show" class="fixed top-4 right-4 z-[10000]">
      <div class="bg-container bg-opacity-95 dark:bg-opacity-95 backdrop-blur rounded-xl shadow-2xl p-6 max-w-sm w-full flex items-center transition-colors duration-200">
        <div class="mr-4 text-xl" :class="type === 'success' ? 'text-success' : 'text-error'">
          <svg v-if="type === 'success'" class="w-10 h-10" fill="currentColor" viewBox="0 0 20 20">
            <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"></path>
          </svg>
          <svg v-else class="w-10 h-10" fill="currentColor" viewBox="0 0 20 20">
            <path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7 4a1 1 0 11-2 0 1 1 0 012 0zm-1-9a1 1 0 00-1 1v4a1 1 0 102 0V6a1 1 0 00-1-1z" clip-rule="evenodd"></path>
          </svg>
        </div>
        <div>
          <h3 class="font-bold text-lg" :class="type === 'success' ? 'text-highlight-success' : 'text-highlight-error'">
            {{ type === 'success' ? '操作成功' : '操作失败' }}
          </h3>
          <p class="text-content">{{ message }}</p>
        </div>
        <button 
          class="ml-auto text-muted hover:text-content"
          @click="$emit('close')"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path>
          </svg>
        </button>
      </div>
    </div>
  </Transition>
</template>

<script>
export default {
  name: 'GlobalMessage',
  props: {
    show: {
      type: Boolean,
      default: false
    },
    message: {
      type: String,
      default: ''
    },
    type: {
      type: String,
      default: 'success',
      validator: (value) => ['success', 'error'].includes(value)
    }
  },
  emits: ['close']
};
</script>

<style scoped>
.slide-fade-enter-active {
  transition: all 0.3s ease-out;
}

.slide-fade-leave-active {
  transition: all 0.3s ease-in;
}

.slide-fade-enter-from {
  transform: translateX(100%);
  opacity: 0;
}

.slide-fade-leave-to {
  transform: translateX(100%);
  opacity: 0;
}
</style>
