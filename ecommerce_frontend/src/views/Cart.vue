<script setup>
import { ref, onMounted } from "vue";
import request from "../api";

const cartList = ref([]);

const loadCart = async () => {
  const res = await request.get("/cart");
  cartList.value = res.data;
};

const removeItem = async (cartId) => {
  await request.delete(`/${cartId}`);
  loadCart();
};

const createOrder = async (item) => {
  await request.post("/order", {
    goods_id: item.goods_id,
    quantity: item.quantity,
  });
  alert("下单成功");
  loadCart();
};

onMounted(loadCart);
</script>

<template>
  <h2>购物车</h2>
  <div v-for="item in cartList" :key="item.cart_id" style="border:1px solid #aaa; margin:10px; padding:10px">
    <img :src="item.image_url" width="80" />
    <p>{{ item.name }}</p>
    <p>单价：￥{{ item.price }}</p>
    <p>数量：{{ item.quantity }}</p>
    <p>小计：￥{{ item.subtotal }}</p>
    <button @click="createOrder(item)">立即下单</button>
    <button @click="removeItem(item.cart_id)">删除</button>
  </div>
</template>