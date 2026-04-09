<template>
  <div class="space-y-6">
    <!-- 页面标题 -->
    <div class="flex flex-col sm:flex-row sm:justify-between sm:items-center gap-4">
      <h2 class="text-3xl font-bold text-content">邮箱配置</h2>
    </div>

    <!-- SMTP配置 -->
    <div class="bg-container rounded-2xl shadow-md p-6">
      <div class="flex justify-between items-center mb-6">
        <h3 class="text-xl font-semibold text-content">SMTP服务器配置</h3>
        <button
          @click="testEmail"
          :disabled="!emailConfig.smtp_host || !emailConfig.smtp_user"
          class="inline-flex items-center gap-2 px-4 py-2 bg-primary text-white rounded-lg hover:bg-primary-dark transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"/>
          </svg>
          发送测试邮件
        </button>
      </div>

      <div class="space-y-4">
        <!-- SMTP服务器地址 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">SMTP服务器地址 *</label>
          <input
            v-model="emailConfig.smtp_host"
            type="text"
            placeholder="如: smtp.qq.com"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
        </div>

        <!-- SMTP端口 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">SMTP端口 *</label>
          <input
            v-model="emailConfig.smtp_port"
            type="number"
            placeholder="如: 587 (TLS) 或 465 (SSL)"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
          <p class="mt-1 text-xs text-muted">常用端口: 587 (TLS), 465 (SSL), 25</p>
        </div>

        <!-- SMTP用户名 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">SMTP用户名（邮箱地址）*</label>
          <input
            v-model="emailConfig.smtp_user"
            type="email"
            placeholder="如: your@email.com"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
        </div>

        <!-- SMTP密码 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">SMTP密码或授权码 *</label>
          <div class="relative">
            <input
              v-model="emailConfig.smtp_password"
              :type="showPassword ? 'text' : 'password'"
              placeholder="请输入SMTP密码或授权码"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200 pr-12"
            />
            <button
              @click="showPassword = !showPassword"
              type="button"
              class="absolute right-3 top-1/2 -translate-y-1/2 text-muted hover:text-content transition-colors"
            >
              <svg v-if="!showPassword" class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/>
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"/>
              </svg>
              <svg v-else class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13.875 18.825A10.05 10.05 0 0112 19c-4.478 0-8.268-2.943-9.543-7a9.97 9.97 0 011.563-3.029m5.858.908a3 3 0 114.243 4.243M9.878 9.878l4.242 4.242M9.88 9.88l-3.29-3.29m7.532 7.532l3.29 3.29M3 3l3.59 3.59m0 0A9.953 9.953 0 0112 5c4.478 0 8.268 2.943 9.543 7a10.025 10.025 0 01-4.132 5.411m0 0L21 21"/>
              </svg>
            </button>
          </div>
          <p class="mt-1 text-xs text-muted">QQ邮箱/163邮箱等需要使用授权码，而非登录密码</p>
        </div>

        <!-- 发件人显示名称 -->
        <div>
          <label class="block text-sm font-medium text-content mb-2">发件人显示名称</label>
          <input
            v-model="emailConfig.smtp_from_name"
            type="text"
            placeholder="如: 咖啡机商城"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
        </div>

        <!-- 保存按钮 -->
        <div class="flex justify-end pt-4">
          <button
            @click="saveEmailConfig"
            class="px-6 py-2.5 bg-primary text-white rounded-lg hover:bg-primary-dark transition-all duration-200 shadow-md hover:shadow-lg"
          >
            保存配置
          </button>
        </div>
      </div>
    </div>

    <!-- 邮件模板管理 -->
    <div class="bg-container rounded-2xl shadow-md p-6">
      <div class="flex justify-between items-center mb-6">
        <h3 class="text-xl font-semibold text-content">邮件模板管理</h3>
        <button
          @click="showAddTemplateModal = true"
          class="inline-flex items-center gap-2 px-4 py-2 bg-primary text-white rounded-lg hover:bg-primary-dark transition-all duration-200"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/>
          </svg>
          新增模板
        </button>
      </div>

      <!-- 模板列表 -->
      <div class="space-y-4">
        <div v-for="template in templates" :key="template.id" class="bg-surface rounded-lg p-4 hover:shadow-md transition-all duration-200">
          <div class="flex justify-between items-start">
            <div class="flex-1">
              <h4 class="text-lg font-semibold text-content">{{ template.name }}</h4>
              <p class="text-sm text-muted mt-1">Key: {{ template.template_key }}</p>
              <p class="text-sm text-content mt-2">主题: {{ template.subject }}</p>
              <p class="text-xs text-muted mt-1">更新时间: {{ formatDate(template.updated_at) }}</p>
            </div>
            <button
              @click="editTemplate(template)"
              class="text-primary hover:text-primary-dark transition-colors duration-150"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"/>
              </svg>
            </button>
          </div>
        </div>
        <div v-if="templates.length === 0" class="text-center py-8 text-muted">
          暂无邮件模板
        </div>
      </div>
    </div>

    <!-- 新增/编辑模板模态框 -->
    <div v-if="showAddTemplateModal || showEditTemplateModal" class="fixed inset-0 bg-black bg-opacity-50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="bg-container rounded-2xl shadow-2xl max-w-4xl w-full max-h-[90vh] overflow-y-auto">
        <div class="border-b border-divider px-6 py-4 flex justify-between items-center sticky top-0 bg-container z-10">
          <h3 class="text-2xl font-bold text-content">{{ showEditTemplateModal ? '编辑模板' : '新增模板' }}</h3>
          <button @click="closeTemplateModal" class="text-muted hover:text-content transition-colors">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <div class="p-6 space-y-6">
          <!-- 模板Key -->
          <div v-if="!showEditTemplateModal">
            <label class="block text-sm font-medium text-content mb-2">模板Key *</label>
            <input
              v-model="templateForm.template_key"
              type="text"
              placeholder="如: order_confirmation"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
            />
            <p class="mt-1 text-xs text-muted">用于识别模板的唯一标识符</p>
          </div>

          <!-- 模板名称 -->
          <div v-if="!showEditTemplateModal">
            <label class="block text-sm font-medium text-content mb-2">模板名称 *</label>
            <input
              v-model="templateForm.name"
              type="text"
              placeholder="如: 订单确认邮件"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
            />
          </div>

          <!-- 邮件主题 -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">邮件主题 *</label>
            <input
              v-model="templateForm.subject"
              type="text"
              placeholder="如: 您的订单已确认"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
            />
          </div>

          <!-- HTML内容 -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">HTML内容 *</label>
            <textarea
              v-model="templateForm.body_html"
              rows="12"
              placeholder="HTML格式的邮件内容，可使用变量如 ${verification_code}"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200 font-mono text-sm"
            ></textarea>
            <p class="mt-1 text-xs text-muted">支持HTML标签，可使用 ${变量名} 作为占位符</p>
          </div>

          <!-- 纯文本内容 -->
          <div>
            <label class="block text-sm font-medium text-content mb-2">纯文本内容</label>
            <textarea
              v-model="templateForm.body_text"
              rows="6"
              placeholder="纯文本格式的邮件内容（可选）"
              class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
            ></textarea>
          </div>
        </div>

        <div class="border-t border-divider px-6 py-4 flex justify-end gap-3 sticky bottom-0 bg-container">
          <button
            @click="closeTemplateModal"
            class="px-6 py-2.5 border border-divider text-content rounded-lg hover:bg-surface transition-all duration-200"
          >
            取消
          </button>
          <button
            @click="saveTemplate"
            class="px-6 py-2.5 bg-primary text-white rounded-lg hover:bg-primary-dark transition-all duration-200 shadow-md hover:shadow-lg"
          >
            保存
          </button>
        </div>
      </div>
    </div>

    <!-- 测试邮件模态框 -->
    <div v-if="showTestEmailModal" class="fixed inset-0 bg-black bg-opacity-50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="bg-container rounded-2xl shadow-2xl max-w-md w-full">
        <div class="border-b border-divider px-6 py-4 flex justify-between items-center">
          <h3 class="text-2xl font-bold text-content">发送测试邮件</h3>
          <button @click="showTestEmailModal = false" class="text-muted hover:text-content transition-colors">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <div class="p-6">
          <label class="block text-sm font-medium text-content mb-2">收件人邮箱</label>
          <input
            v-model="testEmailAddress"
            type="email"
            placeholder="请输入收件人邮箱"
            class="w-full px-4 py-2.5 bg-surface border border-divider rounded-lg focus:ring-2 focus:ring-primary focus:border-primary text-content transition-all duration-200"
          />
        </div>

        <div class="border-t border-divider px-6 py-4 flex justify-end gap-3">
          <button
            @click="showTestEmailModal = false"
            class="px-6 py-2.5 border border-divider text-content rounded-lg hover:bg-surface transition-all duration-200"
          >
            取消
          </button>
          <button
            @click="sendTestEmail"
            class="px-6 py-2.5 bg-primary text-white rounded-lg hover:bg-primary-dark transition-all duration-200 shadow-md hover:shadow-lg"
          >
            发送
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue';

export default {
  name: 'EmailSettings',
  emits: ['show-message', 'confirm'],
  setup(props, { emit }) {
    const emailConfig = ref({
      smtp_host: '',
      smtp_port: '587',
      smtp_user: '',
      smtp_password: '',
      smtp_from_name: '咖啡机商城'
    });
    const showPassword = ref(false);
    const templates = ref([]);
    const showAddTemplateModal = ref(false);
    const showEditTemplateModal = ref(false);
    const showTestEmailModal = ref(false);
    const testEmailAddress = ref('');
    const templateForm = ref({
      template_key: '',
      name: '',
      subject: '',
      body_html: '',
      body_text: ''
    });
    const editingTemplateId = ref(null);

    // 格式化日期
    const formatDate = (dateString) => {
      if (!dateString) return '-';
      const date = new Date(dateString);
      return date.toLocaleString('zh-CN', { 
        year: 'numeric', 
        month: '2-digit', 
        day: '2-digit',
        hour: '2-digit',
        minute: '2-digit'
      });
    };

    // 获取邮箱配置
    const fetchEmailConfig = async () => {
      try {
        const response = await fetch('http://localhost:5000/api/system/email-config', {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('access_token')}`
          }
        });
        const data = await response.json();
        emailConfig.value = {
          smtp_host: data.smtp_host || '',
          smtp_port: data.smtp_port || '587',
          smtp_user: data.smtp_user || '',
          smtp_password: data.smtp_password || '',
          smtp_from_name: data.smtp_from_name || '咖啡机商城'
        };
      } catch (error) {
        console.error('获取邮箱配置失败:', error);
        emit('show-message', '获取邮箱配置失败', 'error');
      }
    };

    // 保存邮箱配置
    const saveEmailConfig = async () => {
      if (!emailConfig.value.smtp_host) {
        emit('show-message', '请输入SMTP服务器地址', 'error');
        return;
      }
      if (!emailConfig.value.smtp_user) {
        emit('show-message', '请输入SMTP用户名', 'error');
        return;
      }

      try {
        const response = await fetch('http://localhost:5000/api/system/email-config', {
          method: 'PUT',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${localStorage.getItem('access_token')}`
          },
          body: JSON.stringify(emailConfig.value)
        });

        if (response.ok) {
          emit('show-message', '邮箱配置保存成功', 'success');
          fetchEmailConfig();
        } else {
          const data = await response.json();
          emit('show-message', data.message || '保存失败', 'error');
        }
      } catch (error) {
        console.error('保存邮箱配置失败:', error);
        emit('show-message', '保存邮箱配置失败', 'error');
      }
    };

    // 获取邮件模板列表
    const fetchTemplates = async () => {
      try {
        const response = await fetch('http://localhost:5000/api/system/email-templates', {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('access_token')}`
          }
        });
        const data = await response.json();
        templates.value = data || [];
      } catch (error) {
        console.error('获取邮件模板失败:', error);
        emit('show-message', '获取邮件模板失败', 'error');
      }
    };

    // 编辑模板
    const editTemplate = (template) => {
      editingTemplateId.value = template.id;
      templateForm.value = {
        template_key: template.template_key,
        name: template.name,
        subject: template.subject,
        body_html: template.body_html || '',
        body_text: template.body_text || ''
      };
      showEditTemplateModal.value = true;
    };

    // 保存模板
    const saveTemplate = async () => {
      if (!showEditTemplateModal.value) {
        if (!templateForm.value.template_key) {
          emit('show-message', '请输入模板Key', 'error');
          return;
        }
        if (!templateForm.value.name) {
          emit('show-message', '请输入模板名称', 'error');
          return;
        }
      }
      if (!templateForm.value.subject) {
        emit('show-message', '请输入邮件主题', 'error');
        return;
      }
      if (!templateForm.value.body_html) {
        emit('show-message', '请输入HTML内容', 'error');
        return;
      }

      try {
        const url = showEditTemplateModal.value 
          ? `http://localhost:5000/api/system/email-templates/${editingTemplateId.value}`
          : 'http://localhost:5000/api/system/email-templates';
        
        const response = await fetch(url, {
          method: showEditTemplateModal.value ? 'PUT' : 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${localStorage.getItem('access_token')}`
          },
          body: JSON.stringify(templateForm.value)
        });

        if (response.ok) {
          emit('show-message', showEditTemplateModal.value ? '模板更新成功' : '模板创建成功', 'success');
          closeTemplateModal();
          fetchTemplates();
        } else {
          const data = await response.json();
          emit('show-message', data.message || '保存失败', 'error');
        }
      } catch (error) {
        console.error('保存模板失败:', error);
        emit('show-message', '保存模板失败', 'error');
      }
    };

    // 关闭模板模态框
    const closeTemplateModal = () => {
      showAddTemplateModal.value = false;
      showEditTemplateModal.value = false;
      templateForm.value = {
        template_key: '',
        name: '',
        subject: '',
        body_html: '',
        body_text: ''
      };
      editingTemplateId.value = null;
    };

    // 测试邮件
    const testEmail = () => {
      showTestEmailModal.value = true;
      testEmailAddress.value = emailConfig.value.smtp_user;
    };

    // 发送测试邮件
    const sendTestEmail = async () => {
      if (!testEmailAddress.value) {
        emit('show-message', '请输入收件人邮箱', 'error');
        return;
      }

      try {
        const response = await fetch('http://localhost:5000/api/system/email-test', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${localStorage.getItem('access_token')}`
          },
          body: JSON.stringify({ email: testEmailAddress.value })
        });

        const data = await response.json();
        if (response.ok) {
          emit('show-message', '测试邮件发送成功，请检查收件箱', 'success');
          showTestEmailModal.value = false;
        } else {
          emit('show-message', data.message || '发送失败', 'error');
        }
      } catch (error) {
        console.error('发送测试邮件失败:', error);
        emit('show-message', '发送测试邮件失败', 'error');
      }
    };

    onMounted(() => {
      fetchEmailConfig();
      fetchTemplates();
    });

    return {
      emailConfig,
      showPassword,
      templates,
      showAddTemplateModal,
      showEditTemplateModal,
      showTestEmailModal,
      testEmailAddress,
      templateForm,
      formatDate,
      saveEmailConfig,
      fetchTemplates,
      editTemplate,
      saveTemplate,
      closeTemplateModal,
      testEmail,
      sendTestEmail
    };
  }
};
</script>
