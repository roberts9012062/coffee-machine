import { reactive } from 'vue';
import { apiService } from '../services/api';

export const siteConfig = reactive({
  site_name: '咖啡机商城',
  site_description: '专业的咖啡机销售平台',
  site_keywords: '咖啡机, 意式咖啡机, 胶囊咖啡机',
  site_logo: '',
  site_favicon: '',
  site_copyright: '© 2025 咖啡机商城. 保留所有权利.',
  site_icp: '',
  seo_title: '{page} - {site}',
  default_share_image: '',
  
  async fetchConfig() {
    try {
      const data = await apiService.getPublicConfig();
      if (data) {
        Object.keys(data).forEach(key => {
          if (data[key]) {
            this[key] = data[key];
          }
        });
        this.updateMeta();
      }
    } catch (error) {
      console.error('获取网站配置失败:', error);
    }
  },
  
  updateMeta() {
    // Update Document Title (this is usually handled by router guards, but we can set a default)
    if (document.title === 'Vite App' || document.title === '咖啡机商城') {
        document.title = this.site_name;
    }
    
    // Update Meta Tags
    this.setMetaTag('description', this.site_description);
    this.setMetaTag('keywords', this.site_keywords);
    
    // Update Favicon
    if (this.site_favicon) {
        let link = document.querySelector("link[rel~='icon']");
        if (!link) {
            link = document.createElement('link');
            link.rel = 'icon';
            document.head.appendChild(link);
        }
        link.href = this.site_favicon;
    }
  },
  
  setMetaTag(name, content) {
      let meta = document.querySelector(`meta[name="${name}"]`);
      if (!meta) {
          meta = document.createElement('meta');
          meta.name = name;
          document.head.appendChild(meta);
      }
      meta.content = content;
  }
});
