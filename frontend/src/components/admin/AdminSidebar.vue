<template>
  <aside class="lg:col-span-1">
    <nav class="bg-container rounded-lg shadow-md p-4 transition-colors duration-200">
      <!-- 菜单列表 -->
      <ul class="space-y-2">
        <li v-for="item in menuItems" :key="item.id">
          <button 
            @click="$emit('menu-change', item.id)"
            :class="[
              'w-full text-left px-3 py-2 rounded-md font-medium flex items-center transition-all duration-200 group', 
              activeSection === item.id 
                ? 'bg-primary text-white shadow-md' 
                : 'text-content hover:bg-secondary-light'
            ]"
          >
            <svg 
              class="w-5 h-5 mr-2 transition-opacity duration-200 group-hover:opacity-80" 
              :class="{ 'opacity-100 drop-shadow-sm': activeSection === item.id }"
              fill="none" 
              stroke="currentColor" 
              viewBox="0 0 24 24"
            >
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" :d="item.icon"></path>
            </svg>
            <span>{{ item.label }}</span>
          </button>
        </li>
      </ul>
    </nav>
  </aside>
</template>

<script>
export default {
  name: 'AdminSidebar',
  props: {
    activeSection: {
      type: String,
      required: true
    },
    menuItems: {
      type: Array,
      required: true
    }
  },
  emits: ['menu-change']
};
</script>
