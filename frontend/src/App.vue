<template>
  <div id="app">
    <header class="app-header">
      <h1>🛍️ Mini Store</h1>
      <p>Каталог товаров</p>
    </header>

    <main class="app-main">
      <ProductsList />
    </main>
  </div>
</template>

<script setup lang="ts">
import ProductsList from './components/ProductsList.vue';
</script>

<style scoped>
#app {
  min-height: 100vh;
  background: #f8f9fb;
  color: #2d3748;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
}

.app-header {
  padding: 1rem 2rem;
  text-align: center;
  background: white;
  border-bottom: 1px solid #e2e8f0;
}

.app-main {
  padding: 1rem;
  max-width: 600px;
  margin: 0 auto;
}
</style>
