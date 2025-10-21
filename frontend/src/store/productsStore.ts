import { defineStore } from 'pinia';
import { ref } from 'vue';
import { products as mockProducts } from '@/data/products';

export const useProductsStore = defineStore('products', () => {
  const products = ref(mockProducts);
  const favorites = ref<number[]>([]);
  const selectedProduct = ref(null);

  const toggleFavorite = (id: number) => {
    if (favorites.value.includes(id)) {
      favorites.value = favorites.value.filter(fav => fav !== id);
    } else {
      favorites.value.push(id);
    }
  };

  const selectProduct = (product: any) => {
    selectedProduct.value = product;
  };

  const clearSelected = () => {
    selectedProduct.value = null;
  };

  return {
    products,
    favorites,
    selectedProduct,
    toggleFavorite,
    selectProduct,
    clearSelected,
  };
});
