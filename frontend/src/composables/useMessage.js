import { ref } from 'vue';

/**
 * 消息提示组合式函数
 */
export function useMessage() {
  const showMessage = ref(false);
  const message = ref('');
  const messageType = ref('success');
  let messageTimer = null;

  /**
   * 显示全局消息
   * @param {string} msg - 消息内容
   * @param {string} type - 消息类型 'success' | 'error'
   */
  const showGlobalMessage = (msg, type = 'success') => {
    message.value = msg;
    messageType.value = type;
    showMessage.value = true;
    
    // 自动隐藏消息
    if (messageTimer) {
      clearTimeout(messageTimer);
    }
    messageTimer = setTimeout(() => {
      showMessage.value = false;
    }, 3000);
  };

  /**
   * 隐藏消息
   */
  const hideMessage = () => {
    showMessage.value = false;
    if (messageTimer) {
      clearTimeout(messageTimer);
    }
  };

  return {
    showMessage,
    message,
    messageType,
    showGlobalMessage,
    hideMessage
  };
}
