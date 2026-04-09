<template>
  <div class="max-w-md mx-auto bg-white rounded-lg shadow-md p-8">
    <h1 class="text-2xl font-bold text-center mb-6">用户注册</h1>
    
    <form @submit.prevent="register">
      <div class="space-y-4">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">用户名</label>
          <input 
            type="text" 
            v-model="form.username" 
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
            placeholder="请输入用户名"
            required
          >
          <div v-if="errors.username" class="text-red-500 text-sm mt-1">{{ errors.username }}</div>
        </div>
        
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">邮箱</label>
          <div class="flex space-x-2">
              <input 
                type="email" 
                v-model="form.email" 
                class="flex-1 px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
                placeholder="请输入邮箱"
                required
              >
              <button 
                type="button" 
                @click="sendCode" 
                class="btn btn-secondary whitespace-nowrap w-32 flex items-center justify-center"
                :disabled="codeSending || countdown > 0"
              >
                {{ countdown > 0 ? `${countdown}s` : (codeSending ? '发送中...' : '获取验证码') }}
              </button>
          </div>
          <div v-if="errors.email" class="text-red-500 text-sm mt-1">{{ errors.email }}</div>
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">验证码</label>
          <input 
            type="text" 
            v-model="form.code" 
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
            placeholder="请输入6位验证码"
            required
            maxlength="6"
          >
          <div v-if="errors.code" class="text-red-500 text-sm mt-1">{{ errors.code }}</div>
        </div>
        
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">密码</label>
          <input 
            type="password" 
            v-model="form.password" 
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
            placeholder="请输入密码（至少6位）"
            required
            minlength="6"
          >
          <div v-if="errors.password" class="text-red-500 text-sm mt-1">{{ errors.password }}</div>
        </div>
        
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">确认密码</label>
          <input 
            type="password" 
            v-model="form.confirm_password" 
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
            placeholder="请确认密码"
            required
          >
          <div v-if="errors.confirm_password" class="text-red-500 text-sm mt-1">{{ errors.confirm_password }}</div>
        </div>
        
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">姓名</label>
          <input 
            type="text" 
            v-model="form.full_name" 
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
            placeholder="请输入姓名"
          >
        </div>
        
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">电话</label>
          <input 
            type="tel" 
            v-model="form.phone" 
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
            placeholder="请输入电话"
          >
        </div>
      </div>
      
      <div class="mt-6">
        <button type="submit" class="w-full btn btn-primary py-3">
          注册
        </button>
      </div>
      
      <div class="mt-4 text-center text-sm">
        <p>已有账号？<router-link to="/login" class="text-primary hover:underline">去登录</router-link></p>
      </div>
    </form>
    
    <!-- 自定义成功提示模态框 -->
    <div v-if="showSuccessModal" class="fixed inset-0 bg-black bg-opacity-50 z-50 flex items-center justify-center transition-opacity duration-300">
      <div class="bg-white bg-opacity-95 backdrop-blur rounded-xl shadow-2xl p-8 max-w-sm w-full transform transition-all duration-300 ease-out">
        <div class="text-center">
          <div class="mb-4 text-green-500">
            <svg class="w-16 h-16 mx-auto" fill="currentColor" viewBox="0 0 20 20">
              <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"></path>
            </svg>
          </div>
          <h3 class="text-xl font-bold mb-2">注册成功！</h3>
          <p class="text-gray-600 mb-6">账号已创建，现在可以登录了。</p>
          <button 
            class="w-full btn btn-primary"
            @click="handleSuccessConfirm"
          >
            去登录
          </button>
        </div>
      </div>
    </div>
    
    <!-- 自定义错误提示模态框 -->
    <div v-if="showErrorModal" class="fixed inset-0 bg-black bg-opacity-50 z-50 flex items-center justify-center transition-opacity duration-300">
      <div class="bg-white bg-opacity-95 backdrop-blur rounded-xl shadow-2xl p-8 max-w-sm w-full transform transition-all duration-300 ease-out">
        <div class="text-center">
          <div class="mb-4 text-red-500">
            <svg class="w-16 h-16 mx-auto" fill="currentColor" viewBox="0 0 20 20">
              <path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7 4a1 1 0 11-2 0 1 1 0 012 0zm-1-9a1 1 0 00-1 1v4a1 1 0 102 0V6a1 1 0 00-1-1z" clip-rule="evenodd"></path>
            </svg>
          </div>
          <h3 class="text-xl font-bold mb-2">注册失败</h3>
          <p class="text-gray-600 mb-6">{{ errorMessage }}</p>
          <button 
            class="w-full btn btn-primary"
            @click="showErrorModal = false"
          >
            确认
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'RegisterPage',
  data() {
    return {
      form: {
        username: '',
        email: '',
        code: '',
        password: '',
        confirm_password: '',
        full_name: '',
        phone: ''
      },
      errors: {},
      showSuccessModal: false,
      showErrorModal: false,
      errorMessage: '',
      codeSending: false,
      countdown: 0,
      timer: null
    }
  },
  methods: {
    validateForm() {
      this.errors = {}
      
      // 验证用户名
      if (!this.form.username) {
        this.errors.username = '用户名不能为空'
      } else if (this.form.username.length < 3) {
        this.errors.username = '用户名长度不能少于3个字符'
      }
      
      // 验证邮箱
      if (!this.form.email) {
        this.errors.email = '邮箱不能为空'
      } else if (!this.isValidEmail(this.form.email)) {
        this.errors.email = '请输入有效的邮箱地址'
      }
      
      // 验证验证码
      if (!this.form.code) {
        this.errors.code = '验证码不能为空'
      } else if (this.form.code.length !== 6) {
        this.errors.code = '验证码必须为6位'
      }
      
      // 验证密码
      if (!this.form.password) {
        this.errors.password = '密码不能为空'
      } else if (this.form.password.length < 6) {
        this.errors.password = '密码长度不能少于6个字符'
      }
      
      // 验证确认密码
      if (!this.form.confirm_password) {
        this.errors.confirm_password = '请确认密码'
      } else if (this.form.password !== this.form.confirm_password) {
        this.errors.confirm_password = '两次输入的密码不一致'
      }
      
      return Object.keys(this.errors).length === 0
    },
    isValidEmail(email) {
      const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
      return emailRegex.test(email)
    },
    async sendCode() {
        if (!this.form.email) {
            this.errors.email = '请先输入邮箱';
            return;
        }
        if (!this.isValidEmail(this.form.email)) {
            this.errors.email = '请输入有效的邮箱地址';
            return;
        }
        
        this.codeSending = true;
        this.errors.email = ''; // Clear error
        
        try {
            const { apiService } = await import('../services/api');
            await apiService.sendVerificationCode(this.form.email);
            // Start countdown
            this.countdown = 60;
            this.timer = setInterval(() => {
                this.countdown--;
                if (this.countdown <= 0) {
                    clearInterval(this.timer);
                    this.timer = null;
                }
            }, 1000);
            // alert('验证码已发送，请查收邮件'); // 使用更友好的提示，或者不提示直接倒计时
        } catch (error) {
            console.error('发送验证码失败:', error);
            const errorMsg = error.response?.data?.message || '发送失败，请稍后重试';
            this.errorMessage = errorMsg;
            this.showErrorModal = true;
        } finally {
            this.codeSending = false;
        }
    },
    register() {
      if (this.validateForm()) {
        try {
          import('../services/api').then(({ apiService }) => {
            apiService.register(this.form).then(data => {
              this.showSuccessModal = true
            }).catch(error => {
              console.error('注册失败:', error)
              const errorMsg = error.response?.data?.message || '注册失败，请稍后重试'
              this.errorMessage = errorMsg
              this.showErrorModal = true
            })
          })
        } catch (error) {
          console.error('注册错误:', error)
          this.errorMessage = '网络错误，请稍后重试'
          this.showErrorModal = true
        }
      }
    },
    handleSuccessConfirm() {
      this.showSuccessModal = false
      this.$router.push('/login')
    }
  },
  beforeUnmount() {
      if (this.timer) clearInterval(this.timer);
  }
}
</script>