<script setup>
import { ref, computed } from "vue";
import GoodsList from "./views/GoodsList.vue";
import Cart from "./views/Cart.vue";
import Orders from "./views/Orders.vue";

/**
 * 当前激活页面
 */
const current = ref("goods");

/**
 * 页面映射
 */
const viewMap = {
  goods: GoodsList,
  cart: Cart,
  orders: Orders,
};

const CurrentView = computed(() => viewMap[current.value]);
</script>

<template>
  <div class="app">
    <!-- 主内容区 -->
    <main class="content">
      <component :is="CurrentView" />
    </main>

    <!-- 底部导航 Tab -->
    <footer class="tabbar">
      <div
        class="tab-item"
        :class="{ active: current === 'goods' }"
        @click="current = 'goods'"
      >
        <span class="icon">🛍</span>
        <span class="text">商品</span>
      </div>

      <div
        class="tab-item"
        :class="{ active: current === 'cart' }"
        @click="current = 'cart'"
      >
        <span class="icon">🛒</span>
        <span class="text">购物车</span>
      </div>

      <div
        class="tab-item"
        :class="{ active: current === 'orders' }"
        @click="current = 'orders'"
      >
        <span class="icon">📦</span>
        <span class="text">订单</span>
      </div>
    </footer>
  </div>
</template>

<style scoped>
/* 页面整体 */
.app {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background: #f5f6f8;
}

/* 主体内容 */
.content {
  flex: 1;
  padding: 16px;
  overflow-y: auto;
}

/* 底部导航栏 */
.tabbar {
  height: 56px;
  display: flex;
  border-top: 1px solid #e4e7ed;
  background: #ffffff;
}

/* 单个 Tab */
.tab-item {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  color: #909399;
  font-size: 12px;
  cursor: pointer;
}

.tab-item .icon {
  font-size: 18px;
  line-height: 20px;
}

.tab-item.active {
  color: #409eff;
  font-weight: 600;
}
</style>