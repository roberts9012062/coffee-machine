import { ref, watch, onMounted } from 'vue';
import { apiService } from '@/services/api';

/**
 * 主题切换组合式函数
 * 支持从后端加载风格配置并动态应用CSS变量
 */
export function useTheme() {
  const isDarkMode = ref(false);
  const currentTheme = ref(null);

  /**
   * 从后端加载激活的风格配置
   */
  const loadActiveTheme = async () => {
    try {
      const theme = await apiService.getActiveTheme();
      if (theme && theme.variables) {
        currentTheme.value = theme;
        applyThemeVariables(theme.variables);
      }
    } catch (error) {
      console.warn('无法加载后端风格配置，使用默认CSS变量:', error);
    }
  };

  /**
   * 应用风格变量到document.documentElement
   */
  const applyThemeVariables = (variables) => {
    const root = document.documentElement;
    Object.entries(variables).forEach(([key, value]) => {
      root.style.setProperty(key, value);
    });
  };

  /**
   * 初始化主题
   */
  const initTheme = async () => {
    // 优先从后端加载风格配置
    await loadActiveTheme();
    
    // 检查暗色模式偏好
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme) {
      isDarkMode.value = savedTheme === 'dark';
    } else {
      isDarkMode.value = window.matchMedia('(prefers-color-scheme: dark)').matches;
    }
    applyTheme();
  };

  /**
   * 应用主题（暗色/亮色模式）
   */
  const applyTheme = () => {
    if (isDarkMode.value) {
      document.documentElement.classList.add('dark');
    } else {
      document.documentElement.classList.remove('dark');
    }
  };

  /**
   * 切换主题
   */
  const toggleTheme = () => {
    isDarkMode.value = !isDarkMode.value;
    localStorage.setItem('theme', isDarkMode.value ? 'dark' : 'light');
    applyTheme();
  };

  // 监听主题变化
  watch(isDarkMode, () => {
    applyTheme();
  });

  // 组件挂载时初始化
  onMounted(() => {
    initTheme();
  });

  return {
    isDarkMode,
    currentTheme,
    toggleTheme,
    initTheme,
    loadActiveTheme,
    applyThemeVariables
  };
}
