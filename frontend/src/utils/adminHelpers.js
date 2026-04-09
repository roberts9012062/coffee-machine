/**
 * 管理后台工具函数
 */

/**
 * 格式化日期
 * @param {string} dateString - 日期字符串
 * @returns {string} 格式化后的日期
 */
export function formatDate(dateString) {
  if (!dateString) return '';
  const date = new Date(dateString);
  return date.toLocaleString('zh-CN');
}

/**
 * 格式化金额
 * @param {number} amount - 金额
 * @returns {string} 格式化后的金额
 */
export function formatCurrency(amount) {
  return `¥${Number(amount).toFixed(2)}`;
}

/**
 * 格式化订单状态
 * @param {string} status - 订单状态
 * @returns {object} 包含文本和样式类的对象
 */
export function formatOrderStatus(status) {
  const statusMap = {
    pending: { text: '待付款', class: 'bg-surface-warning text-highlight-warning' },
    paid: { text: '已付款', class: 'bg-surface-info text-highlight-info' },
    shipped: { text: '已发货', class: 'bg-surface-primary text-highlight-primary' },
    delivered: { text: '已送达', class: 'bg-surface-success text-highlight-success' },
    cancelled: { text: '已取消', class: 'bg-surface-error text-highlight-error' }
  };
  return statusMap[status] || { text: status, class: 'bg-surface-neutral text-muted' };
}

/**
 * 文件上传处理
 * @param {File} file - 上传的文件
 * @param {Function} uploadFunc - 上传函数
 * @returns {Promise<string>} 上传后的URL
 */
export async function handleFileUpload(file, uploadFunc) {
  if (!file) return null;
  
  try {
    const response = await uploadFunc(file);
    return response.url;
  } catch (error) {
    console.error('文件上传失败:', error);
    throw new Error('文件上传失败');
  }
}

/**
 * 深拷贝对象
 * @param {any} obj - 要拷贝的对象
 * @returns {any} 拷贝后的对象
 */
export function deepClone(obj) {
  if (obj === null || typeof obj !== 'object') return obj;
  return JSON.parse(JSON.stringify(obj));
}

/**
 * 防抖函数
 * @param {Function} func - 要防抖的函数
 * @param {number} delay - 延迟时间(ms)
 * @returns {Function} 防抖后的函数
 */
export function debounce(func, delay = 300) {
  let timer = null;
  return function(...args) {
    if (timer) clearTimeout(timer);
    timer = setTimeout(() => {
      func.apply(this, args);
    }, delay);
  };
}

/**
 * 节流函数
 * @param {Function} func - 要节流的函数
 * @param {number} delay - 延迟时间(ms)
 * @returns {Function} 节流后的函数
 */
export function throttle(func, delay = 300) {
  let lastTime = 0;
  return function(...args) {
    const now = Date.now();
    if (now - lastTime >= delay) {
      func.apply(this, args);
      lastTime = now;
    }
  };
}
