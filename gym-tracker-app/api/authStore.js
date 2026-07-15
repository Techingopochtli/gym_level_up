import { create } from 'zustand';
import AsyncStorage from '@react-native-async-storage/async-storage';
import client from './client';

export const useAuthStore = create((set) => ({
  user: null,
  token: null,
  isLoading: true,

  register: async (email, password) => {
    try {
      const response = await client.post('/auth/register', { email, password });
      return response.data;
    } catch (error) {
      throw error.response?.data || error;
    }
  },

  login: async (email, password) => {
    try {
      const response = await client.post('/auth/login', { email, password });
      const { access_token, user } = response.data;

      await AsyncStorage.setItem('token', access_token);
      set({ user, token: access_token });

      return response.data;
    } catch (error) {
      throw error.response?.data || error;
    }
  },

  logout: async () => {
    await AsyncStorage.removeItem('token');
    set({ user: null, token: null });
  },

  checkAuth: async () => {
    try {
      const token = await AsyncStorage.getItem('token');
      if (token) {
        set({ token });
        const response = await client.get('/auth/me');
        set({ user: response.data });
      }
    } catch (error) {
      await AsyncStorage.removeItem('token');
      set({ user: null, token: null });
    } finally {
      set({ isLoading: false });
    }
  },
}));
