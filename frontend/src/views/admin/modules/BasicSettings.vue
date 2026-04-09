<template>
  <div class="space-y-6">
    <!-- 页面标题 -->
    <div class="flex flex-col sm:flex-row sm:justify-between sm:items-center gap-4">
      <h2 class="text-3xl font-bold text-content">网站设置</h2>
    </div>

    <!-- 基本信息 -->
    <div class="bg-container rounded-2xl shadow-md p-6">
      <h3 class="text-xl font-semibold text-content mb-6">基本信息</h3>
      
      <div class="space-y-4">
        <!-- 网站名称 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">网站名称 *</label>
          <input
            v-model="websiteConfig.site_name"
            type="text"
            placeholder="如: 咖啡机商城"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
        </div>

        <!-- 网站描述 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">网站描述</label>
          <textarea
            v-model="websiteConfig.site_description"
            rows="3"
            placeholder="网站简介，用于SEO和网站展示"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          ></textarea>
        </div>

        <!-- 网站关键词 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">网站关键词</label>
          <input
            v-model="websiteConfig.site_keywords"
            type="text"
            placeholder="用逗号分隔，如: 咖啡机,咖啡设备,商用咖啡机"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
          <p class="mt-1 text-xs text-muted">用于SEO优化，建议3-5个关键词</p>
        </div>

        <!-- SEO标题 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">SEO标题</label>
          <input
            v-model="websiteConfig.seo_title"
            type="text"
            placeholder="用于浏览器标题和搜索引擎显示"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
        </div>
      </div>
    </div>

    <!-- 图片资源 -->
    <div class="bg-container rounded-2xl shadow-md p-6">
      <h3 class="text-xl font-semibold text-content mb-6">图片资源</h3>
      
      <div class="space-y-4">
        <!-- 网站Logo -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">网站Logo URL</label>
          <input
            v-model="websiteConfig.site_logo"
            type="text"
            placeholder="如: /uploads/logo.png"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
          <div v-if="websiteConfig.site_logo" class="mt-2">
            <img :src="websiteConfig.site_logo" alt="Logo预览" class="h-16 object-contain bg-surface rounded p-2" @error="handleImageError">
          </div>
        </div>

        <!-- 网站图标 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">网站图标 (Favicon) URL</label>
          <input
            v-model="websiteConfig.site_favicon"
            type="text"
            placeholder="如: /uploads/favicon.ico"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
          <div v-if="websiteConfig.site_favicon" class="mt-2">
            <img :src="websiteConfig.site_favicon" alt="Favicon预览" class="h-8 w-8 object-contain bg-surface rounded p-1" @error="handleImageError">
          </div>
        </div>

        <!-- 默认分享图片 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">默认分享图片 URL</label>
          <input
            v-model="websiteConfig.default_share_image"
            type="text"
            placeholder="如: /uploads/share-image.jpg"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
          <p class="mt-1 text-xs text-muted">用于社交媒体分享时的默认图片</p>
          <div v-if="websiteConfig.default_share_image" class="mt-2">
            <img :src="websiteConfig.default_share_image" alt="分享图片预览" class="h-32 object-contain bg-surface rounded p-2" @error="handleImageError">
          </div>
        </div>
      </div>
    </div>

    <!-- 法律信息 -->
    <div class="bg-container rounded-2xl shadow-md p-6">
      <h3 class="text-xl font-semibold text-content mb-6">法律信息</h3>
      
      <div class="space-y-4">
        <!-- 版权信息 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">版权信息</label>
          <input
            v-model="websiteConfig.site_copyright"
            type="text"
            placeholder="如: © 2024 咖啡机商城. All rights reserved."
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
        </div>

        <!-- ICP备案号 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">ICP备案号</label>
          <input
            v-model="websiteConfig.site_icp"
            type="text"
            placeholder="如: 京ICP备12345678号"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
          <p class="mt-1 text-xs text-muted">中国大陆网站需要填写ICP备案号</p>
        </div>
      </div>
    </div>

    <!-- 联系我们 -->
    <div class="bg-container rounded-2xl shadow-md p-6">
      <h3 class="text-xl font-semibold text-content mb-6">联系我们</h3>
      <p class="text-sm text-muted mb-4">配置网站底部"联系我们"区域显示的内容</p>
      
      <div class="space-y-4">
        <!-- 联系电话 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">联系电话</label>
          <input
            v-model="websiteConfig.contact_phone"
            type="text"
            placeholder="如: 400-123-4567"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
        </div>

        <!-- 邮箱地址 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">邮箱地址</label>
          <input
            v-model="websiteConfig.contact_email"
            type="email"
            placeholder="如: info@coffeemachine.com"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
        </div>

        <!-- 公司地址 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">公司地址</label>
          <input
            v-model="websiteConfig.contact_address"
            type="text"
            placeholder="如: 北京市朝阳区咖啡大厦100号"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
        </div>

        <!-- 营业时间 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">营业时间</label>
          <input
            v-model="websiteConfig.contact_hours"
            type="text"
            placeholder="如: 周一至周五 9:00-18:00"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
        </div>

        <!-- 其他联系信息 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">其他联系信息</label>
          <textarea
            v-model="websiteConfig.contact_other"
            rows="3"
            placeholder="其他需要展示的联系信息（可选）"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          ></textarea>
        </div>
      </div>
    </div>

    <!-- 保存按钮 -->
    <div class="flex justify-end gap-3">
      <button
        @click="resetConfig"
        class="px-6 py-2.5 border border-divider text-content rounded-lg hover:bg-surface transition-all duration-200"
      >
        重置
      </button>
      <button
        @click="saveConfig"
        class="px-6 py-2.5 bg-primary text-white rounded-lg hover:bg-primary-dark transition-all duration-200 shadow-md hover:shadow-lg"
      >
        保存配置
      </button>
    </div>

    <!-- 配置预览 -->
    <div class="bg-container rounded-2xl shadow-md p-6">
      <h3 class="text-xl font-semibold text-content mb-6">配置预览</h3>
      
      <div class="bg-surface rounded-lg p-4 space-y-2 font-mono text-sm">
        <div class="flex justify-between">
          <span class="text-muted">网站名称:</span>
          <span class="text-content">{{ websiteConfig.site_name || '-' }}</span>
        </div>
        <div class="flex justify-between">
          <span class="text-muted">SEO标题:</span>
          <span class="text-content">{{ websiteConfig.seo_title || '-' }}</span>
        </div>
        <div class="flex justify-between">
          <span class="text-muted">Logo:</span>
          <span class="text-content truncate max-w-xs">{{ websiteConfig.site_logo || '-' }}</span>
        </div>
        <div class="flex justify-between">
          <span class="text-muted">Favicon:</span>
          <span class="text-content truncate max-w-xs">{{ websiteConfig.site_favicon || '-' }}</span>
        </div>
        <div class="flex justify-between">
          <span class="text-muted">版权:</span>
          <span class="text-content">{{ websiteConfig.site_copyright || '-' }}</span>
        </div>
        <div class="flex justify-between">
          <span class="text-muted">ICP:</span>
          <span class="text-content">{{ websiteConfig.site_icp || '-' }}</span>
        </div>
        <div class="border-t border-divider my-2 pt-2">
          <div class="text-muted text-xs mb-2">联系信息:</div>
        </div>
        <div class="flex justify-between">
          <span class="text-muted">电话:</span>
          <span class="text-content">{{ websiteConfig.contact_phone || '-' }}</span>
        </div>
        <div class="flex justify-between">
          <span class="text-muted">邮箱:</span>
          <span class="text-content">{{ websiteConfig.contact_email || '-' }}</span>
        </div>
        <div class="flex justify-between">
          <span class="text-muted">地址:</span>
          <span class="text-content truncate max-w-xs">{{ websiteConfig.contact_address || '-' }}</span>
        </div>
        <div class="flex justify-between">
          <span class="text-muted">营业时间:</span>
          <span class="text-content">{{ websiteConfig.contact_hours || '-' }}</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue';

export default {
  name: 'BasicSettings',
  emits: ['show-message'],
  setup(props, { emit }) {
    const websiteConfig = ref({
      site_name: '',
      site_description: '',
      site_keywords: '',
      seo_title: '',
      site_logo: '',
      site_favicon: '',
      default_share_image: '',
      site_copyright: '',
      site_icp: '',
      contact_phone: '',
      contact_email: '',
      contact_address: '',
      contact_hours: '',
      contact_other: ''
    });

    const originalConfig = ref({});

    // 获取网站配置
    const fetchWebsiteConfig = async () => {
      try {
        const response = await fetch('http://localhost:5000/api/system/website-config', {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('access_token')}`
          }
        });
        const data = await response.json();
        websiteConfig.value = {
          site_name: data.site_name || '',
          site_description: data.site_description || '',
          site_keywords: data.site_keywords || '',
          seo_title: data.seo_title || '',
          site_logo: data.site_logo || '',
          site_favicon: data.site_favicon || '',
          default_share_image: data.default_share_image || '',
          site_copyright: data.site_copyright || '',
          site_icp: data.site_icp || '',
          contact_phone: data.contact_phone || '',
          contact_email: data.contact_email || '',
          contact_address: data.contact_address || '',
          contact_hours: data.contact_hours || '',
          contact_other: data.contact_other || ''
        };
        // 保存原始配置用于重置
        originalConfig.value = { ...websiteConfig.value };
      } catch (error) {
        console.error('获取网站配置失败:', error);
        emit('show-message', '获取网站配置失败', 'error');
      }
    };

    // 保存网站配置
    const saveConfig = async () => {
      if (!websiteConfig.value.site_name) {
        emit('show-message', '请输入网站名称', 'error');
        return;
      }

      try {
        const response = await fetch('http://localhost:5000/api/system/website-config', {
          method: 'PUT',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${localStorage.getItem('access_token')}`
          },
          body: JSON.stringify(websiteConfig.value)
        });

        if (response.ok) {
          emit('show-message', '网站配置保存成功', 'success');
          originalConfig.value = { ...websiteConfig.value };
        } else {
          const data = await response.json();
          emit('show-message', data.message || '保存失败', 'error');
        }
      } catch (error) {
        console.error('保存网站配置失败:', error);
        emit('show-message', '保存网站配置失败', 'error');
      }
    };

    // 重置配置
    const resetConfig = () => {
      websiteConfig.value = { ...originalConfig.value };
      emit('show-message', '配置已重置', 'info');
    };

    // 处理图片加载错误
    const handleImageError = (event) => {
      event.target.style.display = 'none';
    };

    onMounted(() => {
      fetchWebsiteConfig();
    });

    return {
      websiteConfig,
      saveConfig,
      resetConfig,
      handleImageError
    };
  }
};
</script>
