<script setup>
import { ref, onMounted } from "vue";
import request from "../api";

/**
 * 商品列表
 */
const goodsList = ref([]);

/**
 * 加载商品数据
 */
const loadGoods = async () => {
  try {
    const res = await request.get("/goods");
    goodsList.value = res.data;
  } catch (e) {
    console.error("加载商品失败", e);
  }
};

/**
 * 加入购物车
 */
const addToCart = async (goods) => {
  if (goods.stock <= 0) {
    alert("库存不足，无法加入购物车");
    return;
  }
  await request.post("/cart", {
    goods_id: goods.id,
    quantity: 1,
  });
  alert("加入购物车成功");
};

onMounted(loadGoods);
</script>

<template>
  <div class="goods-page">
    <h2 class="title">商品列表</h2>

    <div class="goods-grid">
      <div class="goods-card" v-for="g in goodsList" :key="g.id">
        <img
          class="goods-img"
          :src="g.image_url || 'https://via.placeholder.com/150'"
          alt="商品图片"
        />

        <div class="goods-info">
          <div class="goods-name">{{ g.name }}</div>
          <div class="goods-price">￥{{ g.price }}</div>
          <div class="goods-stock">
            库存：
            <span :class="{ empty: g.stock <= 0 }">{{ g.stock }}</span>
          </div>
        </div>

        <button
          class="add-btn"
          :disabled="g.stock <= 0"
          @click="addToCart(g)"
        >
          {{ g.stock > 0 ? "加入购物车" : "已售罄" }}
        </button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.goods-page {
  padding-bottom: 60px;
}

.title {
  font-size: 18px;
  margin-bottom: 16px;
}

/* 网格布局 */
.goods-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 12px;
}

/* 卡片样式 */
.goods-card {
  background: #fff;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
  display: flex;
  flex-direction: column;
}

.goods-img {
  width: 100%;
  height: 140px;
  object-fit: cover;
  background: #f2f2f2;
}

.goods-info {
  padding: 10px;
  flex: 1;
}

.goods-name {
  font-size: 14px;
  font-weight: 500;
  margin-bottom: 6px;
}

.goods-price {
  color: #f56c6c;
  font-weight: bold;
  margin-bottom: 4px;
}

.goods-stock {
  font-size: 12px;
  color: #909399;
}

.goods-stock .empty {
  color: #f56c6c;
}

/* 按钮 */
.add-btn {
  border: none;
  background: #409eff;
  color: #fff;
  padding: 10px 0;
  cursor: pointer;
}

.add-btn:disabled {
  background: #c0c4cc;
  cursor: not-allowed;
}
</style>