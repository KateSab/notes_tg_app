<template>
  <div class="modal-backdrop" @click.self="close">
    <div class="modal">
      <img :src="product.image" alt="" class="modal-image" />
      <h2>{{ product.title }}</h2>
      <p class="modal-price">{{ product.price }} ₽</p>
      <p class="modal-description">{{ product.description }}</p>

      <div class="modal-actions">
        <button @click="favorite">❤️ В избранное</button>
        <button @click="book">💬 Забронировать</button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { defineProps, defineEmits } from 'vue';
const props = defineProps({ product: Object });
const emit = defineEmits(['close']);

const close = () => emit('close');

const favorite = () => alert('Добавлено в избранное!');
const book = () => {
  const text = encodeURIComponent(`Здравствуйте! Хочу забронировать "${props.product.title}".`);
  window.open(`https://t.me/your_manager_username?text=${text}`, '_blank');
};
</script>

<style scoped>
.modal-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 100;
}

.modal {
  background: white;
  padding: 1.5rem;
  border-radius: 16px;
  max-width: 90%;
  width: 400px;
}

.modal-image {
  width: 100%;
  border-radius: 8px;
  margin-bottom: 1rem;
}

.modal-price {
  font-weight: 600;
  margin-bottom: 0.5rem;
}

.modal-description {
  color: #4a5568;
  margin-bottom: 1rem;
}

.modal-actions {
  display: flex;
  justify-content: space-between;
}
</style>
