/**
 * @vitest-environment happy-dom
 */
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import { quickLinkStore } from '../../src/store/quickLinkStore';
import { apiService } from '../../src/services/api';

// Mock apiService
vi.mock('../../src/services/api', () => ({
  apiService: {
    getQuickLinks: vi.fn()
  }
}));

describe('quickLinkStore', () => {
  beforeEach(() => {
    // Reset store state
    quickLinkStore.links = [];
    quickLinkStore.loading = false;
    quickLinkStore.error = null;
    quickLinkStore.lastUpdated = 0;
    quickLinkStore.pollingId = null;
    
    // Clear localStorage mock
    localStorage.clear();
    
    // Reset mocks
    vi.clearAllMocks();
  });

  afterEach(() => {
    quickLinkStore.stopPolling();
  });

  it('should load from cache if available', async () => {
    const cachedData = {
      links: [{ id: 1, title: 'Cached Link' }],
      timestamp: Date.now()
    };
    localStorage.setItem('quick_links_cache', JSON.stringify(cachedData));

    // Make fetch fail so we can verify cache is preserved
    apiService.getQuickLinks.mockRejectedValue(new Error('Network error'));

    await quickLinkStore.init();
    
    expect(quickLinkStore.links).toHaveLength(1);
    expect(quickLinkStore.links[0].title).toBe('Cached Link');
  });

  it('should fetch from API and update store', async () => {
    const mockLinks = [{ id: 2, title: 'API Link' }];
    apiService.getQuickLinks.mockResolvedValue(mockLinks);

    await quickLinkStore.fetchLinks();

    expect(quickLinkStore.links).toHaveLength(1);
    expect(quickLinkStore.links[0].title).toBe('API Link');
    expect(quickLinkStore.loading).toBe(false);
    expect(quickLinkStore.error).toBeNull();
  });

  it('should handle API errors', async () => {
    apiService.getQuickLinks.mockRejectedValue(new Error('Network error'));

    await quickLinkStore.fetchLinks();

    expect(quickLinkStore.error).toBeTruthy();
    expect(quickLinkStore.loading).toBe(false);
  });

  it('should poll for updates', () => {
    vi.useFakeTimers();
    const fetchSpy = vi.spyOn(quickLinkStore, 'fetchLinks');
    
    quickLinkStore.startPolling();
    
    // Should not call immediately (it's setInterval)
    expect(fetchSpy).not.toHaveBeenCalled();
    
    // Advance time by 30 seconds
    vi.advanceTimersByTime(30000);
    expect(fetchSpy).toHaveBeenCalledTimes(1);
    
    vi.advanceTimersByTime(30000);
    expect(fetchSpy).toHaveBeenCalledTimes(2);
    
    vi.useRealTimers();
  });
});
