<template>
  <div>
    <h1 class="text-2xl font-bold mb-6">购买商品</h1>
    
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
      <!-- 左侧：订单信息 -->
      <div class="lg:col-span-2">
        <!-- 商品信息 -->
        <div class="bg-white rounded-lg shadow-md p-6 mb-6">
          <h2 class="text-xl font-medium mb-4">商品信息</h2>
          <div class="flex flex-col sm:flex-row gap-4">
            <div class="w-24 h-24 bg-gray-200 flex items-center justify-center">
              <img :src="product.images[0]" :alt="product.name" class="object-cover w-full h-full">
            </div>
            <div class="flex-1">
              <h3 class="text-lg font-medium mb-2">{{ product.name }}</h3>
              <div class="flex items-center mb-3">
                <span class="text-primary font-bold mr-4">¥{{ product.price.toFixed(2) }}</span>
                <div class="flex items-center">
                  <button class="px-2 py-1 border border-gray-300 rounded" @click="decreaseQuantity">-</button>
                  <span class="mx-3">{{ quantity }}</span>
                  <button class="px-2 py-1 border border-gray-300 rounded" @click="increaseQuantity">+</button>
                </div>
              </div>
              <div class="text-sm text-gray-600">库存: {{ product.stock }} 件</div>
            </div>
          </div>
        </div>
        
        <!-- 收货地址 -->
        <div class="bg-white rounded-lg shadow-md p-6 mb-6">
          <h2 class="text-xl font-medium mb-4">收货地址</h2>
          <form @submit.prevent="submitOrder">
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">收货人姓名</label>
                <input 
                  type="text" 
                  v-model="shippingInfo.name" 
                  class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
                  required
                >
              </div>
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">联系电话</label>
                <input 
                  type="tel" 
                  v-model="shippingInfo.phone" 
                  class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
                  required
                >
              </div>
            </div>
            <div class="mb-4">
              <label class="block text-sm font-medium text-gray-700 mb-1">详细地址</label>
              <textarea 
                v-model="shippingInfo.address" 
                rows="3" 
                class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
                required
              ></textarea>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-4 mb-4">
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">省/直辖市</label>
                <select v-model="shippingInfo.province" class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary">
                  <option value="北京市">北京市</option>
                  <option value="上海市">上海市</option>
                  <option value="广东省">广东省</option>
                  <option value="江苏省">江苏省</option>
                  <!-- 其他省份 -->
                </select>
              </div>
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">市</label>
                <input 
                  type="text" 
                  v-model="shippingInfo.city" 
                  class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
                  required
                >
              </div>
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">邮政编码</label>
                <input 
                  type="text" 
                  v-model="shippingInfo.zipCode" 
                  class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary"
                  required
                >
              </div>
            </div>
          </form>
        </div>
        
        <!-- 支付方式 -->
        <div class="bg-white rounded-lg shadow-md p-6">
          <h2 class="text-xl font-medium mb-4">支付方式</h2>
          <div class="space-y-3">
            <div class="flex items-center p-3 border border-gray-300 rounded-md cursor-pointer hover:bg-gray-50" @click="selectPayment('alipay')">
              <div class="w-5 h-5 border-2 border-gray-300 rounded-full mr-3 flex items-center justify-center">
                <div v-if="paymentMethod === 'alipay'" class="w-3 h-3 bg-primary rounded-full"></div>
              </div>
              <span class="font-medium">支付宝</span>
            </div>
            <div class="flex items-center p-3 border border-gray-300 rounded-md cursor-pointer hover:bg-gray-50" @click="selectPayment('wechat')">
              <div class="w-5 h-5 border-2 border-gray-300 rounded-full mr-3 flex items-center justify-center">
                <div v-if="paymentMethod === 'wechat'" class="w-3 h-3 bg-primary rounded-full"></div>
              </div>
              <span class="font-medium">微信支付</span>
            </div>
            <div class="flex items-center p-3 border border-gray-300 rounded-md cursor-pointer hover:bg-gray-50" @click="selectPayment('credit_card')">
              <div class="w-5 h-5 border-2 border-gray-300 rounded-full mr-3 flex items-center justify-center">
                <div v-if="paymentMethod === 'credit_card'" class="w-3 h-3 bg-primary rounded-full"></div>
              </div>
              <span class="font-medium">信用卡</span>
            </div>
          </div>
        </div>
      </div>
      
      <!-- 右侧：订单总价 -->
      <div>
        <div class="bg-white rounded-lg shadow-md p-6 sticky top-6">
          <h2 class="text-xl font-medium mb-4">订单总价</h2>
          <div class="space-y-3 mb-6">
            <div class="flex justify-between">
              <span class="text-gray-600">商品总价</span>
              <span>¥{{ subTotal.toFixed(2) }}</span>
            </div>
            <div class="flex justify-between">
              <span class="text-gray-600">运费</span>
              <span>¥{{ shippingFee.toFixed(2) }}</span>
            </div>
            <div class="border-t pt-3 mt-3 flex justify-between font-bold text-lg">
              <span>应付金额</span>
              <span class="text-primary">¥{{ totalAmount.toFixed(2) }}</span>
            </div>
          </div>
          <button class="w-full btn btn-primary py-3" @click="submitOrder">
            提交订单
          </button>
          <div class="mt-4 text-center text-sm text-gray-500">
            <p>提交订单即表示您已同意</p>
            <p><a href="#" class="text-primary hover:underline">《用户协议》</a> 和 <a href="#" class="text-primary hover:underline">《隐私政策》</a></p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'PurchasePage',
  data() {
    return {
      product: {
        id: 1,
        name: '德龙 ECAM 23.420.SW',
        price: 3999.00,
        images: ['https://example.com/image1.jpg']
      },
      quantity: 1,
      shippingInfo: {
        name: '',
        phone: '',
        province: '北京市',
        city: '',
        address: '',
        zipCode: ''
      },
      paymentMethod: 'alipay',
      shippingFee: 0.00 // 免运费
    }
  },
  computed: {
    subTotal() {
      return this.product.price * this.quantity
    },
    totalAmount() {
      return this.subTotal + this.shippingFee
    }
  },
  methods: {
    increaseQuantity() {
      this.quantity++
    },
    decreaseQuantity() {
      if (this.quantity > 1) {
        this.quantity--
      }
    },
    selectPayment(method) {
      this.paymentMethod = method
    },
    submitOrder() {
      // 表单验证
      if (!this.shippingInfo.name || !this.shippingInfo.phone || !this.shippingInfo.city || !this.shippingInfo.address || !this.shippingInfo.zipCode) {
        alert('请填写完整的收货地址信息')
        return
      }
      
      // 实际项目中，这里会调用创建订单的API
      console.log('提交订单', {
        product: this.product,
        quantity: this.quantity,
        shippingInfo: this.shippingInfo,
        paymentMethod: this.paymentMethod,
        totalAmount: this.totalAmount
      })
      
      alert('订单提交成功！')
      // 跳转到订单列表页面
      this.$router.push('/profile')
    }
  }
}
</script>
