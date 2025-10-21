<template>
  <div class="product-list">
    <ProductCard
      v-for="product in products"
      :key="product.id"
      :product="product"
      :is-favorite="favorites.includes(product.id)"
      @favorite="toggleFavorite(product.id)"
      @open-details="selectProduct(product)"
    />

    <ProductModal
      v-if="selectedProduct"
      :product="selectedProduct"
      @close="clearSelected"
    />
  </div>
</template>

<script setup lang="ts">
import { useProductsStore } from '@/store/productsStore';
import { storeToRefs } from 'pinia';
import ProductCard from './ProductCard.vue';
import ProductModal from './ProductModal.vue';

const store = useProductsStore();
const { products, favorites, selectedProduct } = storeToRefs(store);
const { toggleFavorite, selectProduct, clearSelected } = store;
</script>

<style scoped>
.product-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}
</style>
