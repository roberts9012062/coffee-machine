import { reactive, watch } from 'vue';
import { apiService } from '../services/api';

const CACHE_KEY = 'quick_links_cache';
const CACHE_DURATION = 5 * 60 * 1000; // 5 minutes cache validity for initial load
const POLLING_INTERVAL = 30 * 1000; // Poll every 30 seconds

export const quickLinkStore = reactive({
  links: [],
  loading: false,
  error: null,
  lastUpdated: 0,
  pollingId: null,

  async init() {
    // 1. Try to load from local storage first for immediate display
    this.loadFromCache();
    
    // 2. Fetch latest data
    await this.fetchLinks();
    
    // 3. Start polling for updates
    this.startPolling();
  },

  loadFromCache() {
    try {
      const cached = localStorage.getItem(CACHE_KEY);
      if (cached) {
        const data = JSON.parse(cached);
        // If cache is valid or we just want to show something while loading
        this.links = data.links || [];
        this.lastUpdated = data.timestamp || 0;
      }
    } catch (e) {
      console.warn('Failed to load quick links from cache', e);
    }
  },

  async fetchLinks() {
    this.loading = true;
    this.error = null;
    try {
      const data = await apiService.getQuickLinks();
      
      // Update state
      this.links = data;
      this.lastUpdated = Date.now();
      
      // Update cache
      localStorage.setItem(CACHE_KEY, JSON.stringify({
        links: data,
        timestamp: this.lastUpdated
      }));
      
    } catch (err) {
      console.error('Failed to fetch quick links:', err);
      this.error = '无法加载快速链接，请稍后重试';
      // If fetch fails, we still have the cache (if loaded)
    } finally {
      this.loading = false;
    }
  },

  startPolling() {
    if (this.pollingId) return;
    this.pollingId = setInterval(() => {
      this.fetchLinks();
    }, POLLING_INTERVAL);
  },

  stopPolling() {
    if (this.pollingId) {
      clearInterval(this.pollingId);
      this.pollingId = null;
    }
  }
});
