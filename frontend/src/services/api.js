import axios from 'axios';

const api = axios.create({
  baseURL: 'http://localhost:8000/api',
  headers: {
    'Content-Type': 'application/json'
  }
});

export const getCropRecommendation = async (payload) => {
  const response = await api.post('/recommendations/crop', payload);
  return response.data;
};

export const getWeatherAdvisory = async (city = 'New Delhi') => {
  const response = await api.get(`/weather/current?city=${encodeURIComponent(city)}`);
  return response.data;
};

export default api;
