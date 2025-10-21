<template>
  <div class="product-card" @click="openDetails">
    <img :src="product.image" :alt="product.title" class="product-image" />

    <div class="product-info">
      <h3 class="product-title">{{ product.title }}</h3>
      <p class="product-price">{{ product.price }} ₽</p>
    </div>

    <div class="product-actions" @click.stop>
      <button @click="favorite" :class="{ active: isFavorite }">❤️</button>
      <button @click="book">💬</button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { defineProps, defineEmits } from 'vue';
const props = defineProps({
  product: Object,
  isFavorite: Boolean,
});
const emit = defineEmits(['favorite', 'open-details']);

const favorite = () => emit('favorite');
const openDetails = () => emit('open-details');

const book = () => {
  const text = encodeURIComponent(`Здравствуйте! Хочу забронировать "${props.product.title}".`);
  window.open(`https://t.me/your_manager_username?text=${text}`, '_blank');
};
</script>

<style scoped>
.product-card {
  background: white;
  border-radius: 12px;
  padding: 1rem;
  box-shadow: 0 2px 4px rgba(0,0,0,0.05);
  cursor: pointer;
  transition: all 0.2s ease;
}

.product-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 10px rgba(0,0,0,0.1);
}

.product-image {
  width: 100%;
  border-radius: 8px;
  margin-bottom: 0.5rem;
  object-fit: cover;
}

.product-info {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.product-title {
  font-size: 1rem;
  color: #2d3748;
  font-weight: 600;
}

.product-price {
  color: #4a5568;
  font-weight: 500;
}

.product-actions {
  display: flex;
  justify-content: flex-end;
  gap: 0.5rem;
  margin-top: 0.5rem;
}

button {
  background: #f7fafc;
  border: none;
  padding: 0.5rem;
  border-radius: 8px;
  cursor: pointer;
  transition: background-color 0.2s;
}

button:hover {
  background: #edf2f7;
}

button.active {
  background: #fed7d7;
}
</style>
