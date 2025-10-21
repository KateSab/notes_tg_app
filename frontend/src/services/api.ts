import axios from 'axios';

//TODO: заменить на переменные окружения
const API_BASE_URL = 'http://localhost:8000';

export const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 10000,
});

// Интерцептор для обработки ошибок
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response) {
      // Сервер ответил с ошибкой
      console.error('API Error:', error.response.data);
    } else if (error.request) {
      // Запрос был сделан, но ответ не получен
      console.error('Network Error:', error.request);
      error.response = { data: { detail: 'Нет соединения с сервером' } };
    } else {
      // Ошибка в настройках запроса
      console.error('Request Error:', error.message);
    }
    return Promise.reject(error);
  }
);