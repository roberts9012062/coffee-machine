<template>
  <div class="cart-page min-h-screen bg-body py-8 transition-colors duration-200">
    <div class="container mx-auto px-4 max-w-7xl">
      <h1 class="text-3xl font-bold mb-8 text-title">我的购物车</h1>

      <div v-if="loading" class="flex justify-center py-20">
        <div class="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-primary"></div>
      </div>

      <div v-else-if="cartItems.length === 0" class="card py-16 text-center">
        <div class="bg-secondary-light w-24 h-24 rounded-full flex items-center justify-center mx-auto mb-6">
          <svg class="w-12 h-12 text-muted" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 11-4 0 2 2 0 014 0z"></path>
          </svg>
        </div>
        <h2 class="text-xl font-medium text-title mb-2">购物车还是空的</h2>
        <p class="text-muted mb-8">看起来您还没有添加任何商品</p>
        <router-link to="/products" class="btn btn-primary inline-flex items-center">
          <span>去购物</span>
          <svg class="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 8l4 4m0 0l-4 4m4-4H3"></path></svg>
        </router-link>
      </div>

      <div v-else class="flex flex-col lg:flex-row gap-8">
        <!-- Cart Items List -->
        <div class="flex-1 space-y-4">
          <!-- Header Bar -->
          <div class="card p-4 flex items-center justify-between bg-container">
            <div class="flex items-center">
              <label class="inline-flex items-center cursor-pointer">
                <input 
                  type="checkbox" 
                  class="form-checkbox h-5 w-5 text-primary rounded border-medium focus:ring-primary transition duration-150 ease-in-out"
                  :checked="isAllSelected"
                  @change="toggleSelectAll"
                >
                <span class="ml-3 text-content font-medium select-none">全选 ({{ cartItems.length }})</span>
              </label>
            </div>
            <button @click="clearCart" class="text-sm text-muted hover:text-error transition-colors duration-200 flex items-center">
              <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path></svg>
              清空购物车
            </button>
          </div>

          <!-- Items -->
          <div class="card divide-y divide-light bg-container">
            <div v-for="item in cartItems" :key="item.id" class="p-6 flex flex-col sm:flex-row items-center gap-6 hover:bg-body transition-colors duration-200">
              <!-- Checkbox -->
              <div class="flex-shrink-0">
                <input 
                  type="checkbox" 
                  class="form-checkbox h-5 w-5 text-primary rounded border-medium focus:ring-primary cursor-pointer transition duration-150 ease-in-out"
                  v-model="selectedItems"
                  :value="item.id"
                >
              </div>
              
              <!-- Image -->
              <div class="h-24 w-24 flex-shrink-0 overflow-hidden rounded-lg border border-light bg-body">
                <img 
                  :src="item.product?.images?.[0] || '/placeholder.png'" 
                  :alt="item.product?.name" 
                  class="h-full w-full object-cover object-center transform hover:scale-105 transition-transform duration-300"
                >
              </div>

              <!-- Product Info -->
              <div class="flex-1 min-w-0 self-start sm:self-center w-full text-center sm:text-left">
                <h3 class="text-lg font-semibold text-title truncate">
                  <router-link :to="`/products/${item.product_id}`" class="hover:text-primary transition-colors">
                    {{ item.product?.name }}
                  </router-link>
                </h3>
                <p class="mt-1 text-sm text-muted">
                  {{ item.product?.brand }} <span v-if="item.product?.model" class="mx-1">|</span> {{ item.product?.model }}
                </p>
                <div class="mt-2 text-primary font-bold sm:hidden">¥{{ item.product?.price }}</div>
              </div>

              <!-- Price (Desktop) -->
              <div class="hidden sm:block text-content font-medium w-24 text-right">
                ¥{{ item.product?.price }}
              </div>

              <!-- Quantity Control -->
              <div class="flex items-center border border-medium rounded-md overflow-hidden">
                <button 
                  @click="updateQuantity(item, item.quantity - 1)"
                  class="p-2 bg-body hover:bg-secondary-light text-content transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
                  :disabled="item.quantity <= 1"
                >
                  <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 12H4"></path></svg>
                </button>
                <input 
                  type="number" 
                  v-model.number="item.quantity" 
                  @change="updateQuantity(item, item.quantity)"
                  class="w-12 text-center border-none bg-container text-title focus:ring-0 p-1 text-sm appearance-none"
                  min="1"
                >
                <button 
                  @click="updateQuantity(item, item.quantity + 1)"
                  class="p-2 bg-body hover:bg-secondary-light text-content transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
                  :disabled="item.quantity >= item.product?.stock"
                >
                  <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"></path></svg>
                </button>
              </div>

              <!-- Subtotal & Actions -->
              <div class="text-right min-w-[100px]">
                <div class="text-lg font-bold text-title">¥{{ (item.product?.price * item.quantity).toFixed(2) }}</div>
                <button @click="removeItem(item)" class="text-sm text-error hover:text-red-700 hover:underline mt-1 transition-colors">
                  删除
                </button>
              </div>
            </div>
          </div>
        </div>

        <!-- Summary Sidebar -->
        <div class="lg:w-96">
          <div class="card p-6 sticky top-24 bg-container">
            <h2 class="text-xl font-bold text-title mb-6 pb-4 border-b border-light">订单摘要</h2>
            
            <div class="space-y-3 mb-6">
              <div class="flex justify-between text-muted">
                <span>已选商品</span>
                <span>{{ selectedCount }} 件</span>
              </div>
              <div class="flex justify-between text-muted">
                <span>运费</span>
                <span>免运费</span>
              </div>
              <div class="flex justify-between text-muted">
                <span>优惠</span>
                <span>-¥0.00</span>
              </div>
            </div>

            <div class="border-t border-light pt-4 mb-8">
              <div class="flex justify-between items-end">
                <span class="text-base font-medium text-title">总计金额</span>
                <span class="text-3xl font-bold text-primary">¥{{ selectedTotal.toFixed(2) }}</span>
              </div>
              <p class="text-xs text-muted text-right mt-1">含税</p>
            </div>

            <button 
              @click="checkout"
              class="w-full btn btn-primary py-3 text-lg font-semibold shadow-lg hover:shadow-xl transform hover:-translate-y-0.5 transition-all duration-200"
              :disabled="selectedCount === 0"
              :class="{ 'opacity-50 cursor-not-allowed transform-none hover:shadow-lg': selectedCount === 0 }"
            >
              立即结算
            </button>
            
            <div class="mt-6 flex items-center justify-center text-xs text-muted space-x-4">
              <div class="flex items-center">
                <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
                安全支付
              </div>
              <div class="flex items-center">
                <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
                极速发货
              </div>
              <div class="flex items-center">
                <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
                无忧退换
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Delete Confirmation Modal -->
    <transition enter-active-class="transition ease-out duration-200" enter-from-class="opacity-0" enter-to-class="opacity-100" leave-active-class="transition ease-in duration-150" leave-from-class="opacity-100" leave-to-class="opacity-0">
      <div v-if="showDeleteModal" class="fixed inset-0 z-50 overflow-y-auto" aria-labelledby="modal-title" role="dialog" aria-modal="true">
        <div class="flex items-end justify-center min-h-screen pt-4 px-4 pb-20 text-center sm:block sm:p-0">
          <div class="fixed inset-0 bg-overlay transition-opacity" aria-hidden="true" @click="showDeleteModal = false"></div>

          <span class="hidden sm:inline-block sm:align-middle sm:h-screen" aria-hidden="true">&#8203;</span>

          <div class="inline-block align-bottom bg-container rounded-lg text-left overflow-hidden shadow-xl transform transition-all sm:my-8 sm:align-middle sm:max-w-lg sm:w-full">
            <div class="bg-container px-4 pt-5 pb-4 sm:p-6 sm:pb-4">
              <div class="sm:flex sm:items-start">
                <div class="mx-auto flex-shrink-0 flex items-center justify-center h-12 w-12 rounded-full bg-red-100 dark:bg-red-900/30 sm:mx-0 sm:h-10 sm:w-10">
                  <svg class="h-6 w-6 text-error" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
                  </svg>
                </div>
                <div class="mt-3 text-center sm:mt-0 sm:ml-4 sm:text-left">
                  <h3 class="text-lg leading-6 font-medium text-title" id="modal-title">
                    删除商品
                  </h3>
                  <div class="mt-2">
                    <p class="text-sm text-muted">
                      确定要从购物车中删除 "{{ itemToDelete?.product?.name }}" 吗？此操作无法撤销。
                    </p>
                  </div>
                </div>
              </div>
            </div>
            <div class="bg-body px-4 py-3 sm:px-6 sm:flex sm:flex-row-reverse">
              <button 
                type="button" 
                class="w-full inline-flex justify-center rounded-md border border-transparent shadow-sm px-4 py-2 bg-error text-base font-medium text-white hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500 sm:ml-3 sm:w-auto sm:text-sm disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
                @click="confirmDelete"
                :disabled="isDeleting"
              >
                <svg v-if="isDeleting" class="animate-spin -ml-1 mr-2 h-4 w-4 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                  <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                  <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                </svg>
                {{ isDeleting ? '删除中...' : '确认删除' }}
              </button>
              <button 
                type="button" 
                class="mt-3 w-full inline-flex justify-center rounded-md border border-medium shadow-sm px-4 py-2 bg-container text-base font-medium text-content hover:bg-body focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary sm:mt-0 sm:ml-3 sm:w-auto sm:text-sm transition-colors"
                @click="showDeleteModal = false"
                :disabled="isDeleting"
              >
                取消
              </button>
            </div>
          </div>
        </div>
      </div>
    </transition>
  </div>
</template>

<script>
import { apiService } from '../services/api';

export default {
  name: 'CartView',
  data() {
    return {
      cartItems: [],
      selectedItems: [],
      loading: true,
      showDeleteModal: false,
      itemToDelete: null,
      isDeleting: false
    };
  },
  computed: {
    isAllSelected() {
      return this.cartItems.length > 0 && this.selectedItems.length === this.cartItems.length;
    },
    selectedCount() {
      return this.selectedItems.length;
    },
    selectedTotal() {
      return this.cartItems
        .filter(item => this.selectedItems.includes(item.id))
        .reduce((sum, item) => sum + (item.product?.price || 0) * item.quantity, 0);
    }
  },
  mounted() {
    this.fetchCart();
  },
  methods: {
    async fetchCart() {
      this.loading = true;
      try {
        const data = await apiService.getCart();
        this.cartItems = data.items || [];
        // Default select all
        this.selectedItems = this.cartItems.map(item => item.id);
      } catch (error) {
        console.error('Failed to fetch cart:', error);
      } finally {
        this.loading = false;
      }
    },
    toggleSelectAll(event) {
      if (event.target.checked) {
        this.selectedItems = this.cartItems.map(item => item.id);
      } else {
        this.selectedItems = [];
      }
    },
    async updateQuantity(item, newQuantity) {
      if (newQuantity < 1) return;
      if (newQuantity > item.product.stock) {
        alert('库存不足');
        return;
      }
      
      try {
        await apiService.updateCartItem(item.id, { quantity: newQuantity });
        item.quantity = newQuantity;
        this.updateHeaderCartCount(); // Update header count on quantity change
      } catch (error) {
        console.error('Failed to update quantity:', error);
      }
    },
    async removeItem(item) {
      this.itemToDelete = item;
      this.showDeleteModal = true;
    },
    async confirmDelete() {
      if (!this.itemToDelete) return;
      
      this.isDeleting = true;
      try {
        await apiService.removeCartItem(this.itemToDelete.id);
        this.cartItems = this.cartItems.filter(i => i.id !== this.itemToDelete.id);
        this.selectedItems = this.selectedItems.filter(id => id !== this.itemToDelete.id);
        this.updateHeaderCartCount(); // Notify header to update cart count
        this.showDeleteModal = false;
        this.itemToDelete = null;
      } catch (error) {
        console.error('Failed to remove item:', error);
      } finally {
        this.isDeleting = false;
      }
    },
    updateHeaderCartCount() {
      // Calculate total quantity of items
      // If we just deleted an item, cartItems is already updated
      const count = this.cartItems.reduce((sum, item) => sum + item.quantity, 0);
      // Dispatch event for header
      window.dispatchEvent(new CustomEvent('cart-updated'));
    },
    async clearCart() {
      if (!confirm('确定要清空购物车吗？')) return;
      
      try {
        await apiService.clearCart();
        this.cartItems = [];
        this.selectedItems = [];
        this.updateHeaderCartCount();
      } catch (error) {
        console.error('Failed to clear cart:', error);
      }
    },
    checkout() {
      // In a real app, this would navigate to a checkout page with selected items
      // For now, we can create an order directly or navigate to an order creation page
      // Let's assume we navigate to a checkout page (not implemented yet, but we can alert)
      alert('结算功能将跳转到支付页面 (暂未实现)');
    }
  }
};
</script>
