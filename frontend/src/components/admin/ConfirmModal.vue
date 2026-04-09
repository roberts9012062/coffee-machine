<template>
  <Transition name="modal-fade">
    <div v-if="show" class="fixed inset-0 flex items-center justify-center z-[9999] p-4">
      <div class="absolute inset-0 bg-black bg-opacity-50 backdrop-blur-sm transition-opacity duration-300" @click="$emit('cancel')"></div>
      <div class="relative bg-container bg-opacity-95 dark:bg-opacity-95 backdrop-blur-lg rounded-xl shadow-2xl transition-transform duration-300 transform scale-100 max-w-sm w-full">
        <div class="p-6 text-center">
          <div class="mx-auto flex items-center justify-center h-12 w-12 rounded-full bg-surface-warning mb-4">
            <svg class="h-6 w-6 text-highlight-warning" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
            </svg>
          </div>
          <h3 class="text-xl font-bold text-title mb-2">确认操作</h3>
          <p class="text-content mb-6">{{ message }}</p>
          <div class="flex justify-center space-x-3">
            <button 
              @click="$emit('cancel')" 
              class="px-4 py-2 bg-surface-neutral text-title rounded-lg hover:bg-border-light transition-colors duration-200 font-medium"
            >
              取消
            </button>
            <button 
              @click="$emit('confirm')" 
              class="px-4 py-2 bg-error text-white rounded-lg hover:bg-red-700 transition-colors duration-200 font-medium shadow-md"
            >
              确认
            </button>
          </div>
        </div>
      </div>
    </div>
  </Transition>
</template>

<script>
export default {
  name: 'ConfirmModal',
  props: {
    show: {
      type: Boolean,
      default: false
    },
    message: {
      type: String,
      default: '确定要执行此操作吗？'
    }
  },
  emits: ['confirm', 'cancel']
};
</script>

<style scoped>
.modal-fade-enter-active,
.modal-fade-leave-active {
  transition: opacity 0.3s ease;
}

.modal-fade-enter-from,
.modal-fade-leave-to {
  opacity: 0;
}
</style>
