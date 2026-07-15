import React, { useEffect } from 'react';
import { NavigationContainer } from '@react-navigation/native';
import { AuthContext } from './context/AuthContext';
import Navigation from './navigation/Navigation';
import { useAuthStore } from './api/authStore';

export default function App() {
  const { user, isLoading } = useAuthStore();

  useEffect(() => {
    const initAuth = async () => {
      await useAuthStore.getState().checkAuth();
    };
    initAuth();
  }, []);

  if (isLoading) {
    return null;
  }

  return (
    <NavigationContainer>
      <Navigation isSignedIn={!!user} />
    </NavigationContainer>
  );
}
