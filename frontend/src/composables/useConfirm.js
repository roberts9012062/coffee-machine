import { ref } from 'vue';

/**
 * 确认对话框组合式函数
 */
export function useConfirm() {
  const showConfirmModal = ref(false);
  const confirmMessage = ref('');
  const confirmAction = ref(null);

  /**
   * 显示确认对话框
   * @param {string} message - 确认消息
   * @param {Function} action - 确认后的回调函数
   */
  const confirm = (message, action) => {
    confirmMessage.value = message;
    confirmAction.value = action;
    showConfirmModal.value = true;
  };

  /**
   * 取消确认
   */
  const cancelConfirm = () => {
    showConfirmModal.value = false;
    confirmMessage.value = '';
    confirmAction.value = null;
  };

  /**
   * 执行确认操作
   */
  const executeConfirm = async () => {
    if (confirmAction.value) {
      await confirmAction.value();
    }
    cancelConfirm();
  };

  return {
    showConfirmModal,
    confirmMessage,
    confirm,
    cancelConfirm,
    executeConfirm
  };
}
