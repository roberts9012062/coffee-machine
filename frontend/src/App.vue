<template>
  <div id="app" :class="{'admin-container': isAdminRoute, 'front-container': !isAdminRoute}" class="min-h-screen flex flex-col transition-colors duration-200" style="background-color: var(--color-bg-body); color: var(--color-text-content);">
    <header-component></header-component>
    <main class="container mx-auto px-4 py-6 flex-grow" style="background-color: transparent;">
      <router-view></router-view>
    </main>
    <footer-component></footer-component>
  </div>
</template>

<script>
import HeaderComponent from './components/Header.vue'
import FooterComponent from './components/Footer.vue'
import { siteConfig } from './store/siteConfig'
import { apiService } from './services/api'

export default {
  name: 'App',
  components: {
    HeaderComponent,
    FooterComponent
  },
  computed: {
    isAdminRoute() {
      return this.$route.path.startsWith('/admin')
    }
  },
  mounted() {
    siteConfig.fetchConfig();
    this.loadActiveTheme();
    this.initThemeSSE();
  },
  watch: {
    '$route.path'() {
      this.loadActiveTheme();
    }
  },
  methods: {
    async loadActiveTheme() {
      try {
        const theme = await apiService.getActiveTheme();
        const root = document.documentElement;
        
        if (theme && theme.variables) {
          const scope = theme.scope || 'global';
          const isAdmin = this.$route.path.startsWith('/admin');
          
          const isApplicable = scope === 'global' || 
                             (scope === 'admin' && isAdmin) || 
                             (scope === 'frontend' && !isAdmin);
 
          if (isApplicable) {
            Object.entries(theme.variables).forEach(([key, value]) => {
              root.style.setProperty(key, value);
            });
          } else {
            // 如果不适用，则移除这些变量（恢复默认）
            Object.keys(theme.variables).forEach(key => {
              root.style.removeProperty(key);
            });
          }
        }
      } catch (error) {
        console.log('Using default theme');
      }
    },
    initThemeSSE() {
      try {
        const es = new EventSource('/api/themes/events');
        es.onmessage = (evt) => {
          try {
            const payload = JSON.parse(evt.data);
            if (['theme_published', 'theme_activated', 'theme_updated', 'theme_rolled_back'].includes(payload.type)) {
              this.loadActiveTheme();
            }
          } catch (e) {}
        };
      } catch (error) {
        console.log('SSE init failed');
      }
    }
  }
}
</script>
