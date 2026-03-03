<script setup>
import { ref, onMounted } from "vue";
import request from "../api";

const orders = ref([]);

const loadOrders = async () => {
  const res = await request.get("/orders");
  orders.value = res.data;
};

onMounted(loadOrders);
</script>

<template>
  <h2>我的订单</h2>
  <div v-for="o in orders" :key="o.order_id" style="border:1px solid #666; margin:10px; padding:10px">
    <p>订单号：{{ o.order_id }}</p>
    <p>状态：{{ o.status }}</p>
    <p>总金额：￥{{ o.total_amount }}</p>
    <p>创建时间：{{ o.created_at }}</p>
    <ul>
      <li v-for="i in o.items" :key="i.goods_id">
        {{ i.goods_name }} × {{ i.quantity }} (￥{{ i.subtotal }})
      </li>
    </ul>
  </div>
</template>