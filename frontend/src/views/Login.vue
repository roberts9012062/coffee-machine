<template>
  <div class="max-w-md mx-auto bg-white rounded-lg shadow-md p-8">
    <h1 class="text-2xl font-bold text-center mb-6">用户登录</h1>
    
    <form @submit.prevent="login">
      <div class="space-y-4">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">用户名/邮箱</label>
          <input 
            type="text" 
            v-model="form.username" 
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
            placeholder="请输入用户名或邮箱"
            required
          >
          <div v-if="errors.username" class="text-red-500 text-sm mt-1">{{ errors.username }}</div>
        </div>
        
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">密码</label>
          <input 
            type="password" 
            v-model="form.password" 
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
            placeholder="请输入密码"
            required
          >
          <div v-if="errors.password" class="text-red-500 text-sm mt-1">{{ errors.password }}</div>
        </div>
        
        <div class="flex items-center justify-between">
          <div class="flex items-center">
            <input 
              type="checkbox" 
              v-model="form.remember_me" 
              id="remember_me" 
              class="w-4 h-4 text-primary focus:ring-primary border-gray-300 rounded"
            >
            <label for="remember_me" class="ml-2 text-sm text-gray-700">记住密码</label>
          </div>
          <div>
            <a href="#" class="text-sm text-primary hover:underline">忘记密码？</a>
          </div>
        </div>
      </div>
      
      <div class="mt-6">
        <button type="submit" class="w-full btn btn-primary py-3">
          登录
        </button>
      </div>
      
      <div class="mt-4 text-center text-sm">
        <p>没有账号？<router-link to="/register" class="text-primary hover:underline">去注册</router-link></p>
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
          <h3 class="text-xl font-bold mb-2">登录成功！</h3>
          <p class="text-gray-600 mb-6">欢迎回来，{{ userInfo?.username || '用户' }}！</p>
          <button 
            class="w-full btn btn-primary"
            @click="handleSuccessConfirm"
          >
            确认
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
          <h3 class="text-xl font-bold mb-2">登录失败</h3>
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
  name: 'LoginPage',
  data() {
    return {
      form: {
        username: '',
        password: '',
        remember_me: false
      },
      errors: {},
      showSuccessModal: false,
      showErrorModal: false,
      errorMessage: '',
      userInfo: null
    }
  },
  mounted() {
    // 从localStorage获取记住的登录凭证
    const savedEmail = localStorage.getItem('rememberedEmail')
    if (savedEmail) {
      this.form.username = savedEmail
      this.form.remember_me = true
    }
  },
  methods: {
    validateForm() {
      this.errors = {}
      
      // 验证用户名/邮箱
      if (!this.form.username) {
        this.errors.username = '用户名或邮箱不能为空'
      }
      
      // 验证密码
      if (!this.form.password) {
        this.errors.password = '密码不能为空'
      }
      
      return Object.keys(this.errors).length === 0
    },
    async login() {
      if (this.validateForm()) {
        try {
          // 准备登录数据（支持用户名或邮箱）
          const loginData = {
            password: this.form.password
          }
          
          // 判断是邮箱还是用户名
          const isEmail = this.form.username.includes('@')
          if (isEmail) {
            loginData.email = this.form.username
          } else {
            loginData.username = this.form.username
          }
          
          // 实际调用登录API
          import('../services/api').then(({ apiService }) => {
            apiService.login(loginData).then(data => {
              // 处理记住密码
              if (this.form.remember_me) {
                localStorage.setItem('rememberedEmail', this.form.username)
              } else {
                localStorage.removeItem('rememberedEmail')
              }
              
              // 保存token和用户信息到本地存储
              localStorage.setItem('access_token', data.access_token)
              localStorage.setItem('user', JSON.stringify(data.user))
              
              // 显示自定义成功模态框
              this.userInfo = data.user
              this.showSuccessModal = true
            }).catch(error => {
              console.error('登录失败:', error)
              const errorMsg = error.response?.data?.message || '未知错误'
              // 显示自定义错误模态框
              this.errorMessage = errorMsg
              this.showErrorModal = true
            })
          })
        } catch (error) {
          console.error('登录错误:', error)
          // 显示自定义错误模态框
          this.errorMessage = '网络错误，请稍后重试'
          this.showErrorModal = true
        }
      }
    },
    handleSuccessConfirm() {
      // 关闭成功模态框并根据用户角色跳转
      this.showSuccessModal = false
      if (this.userInfo?.is_admin) {
        this.$router.push('/admin')
      } else {
        this.$router.push('/')
      }
    }
  }
}
</script>
