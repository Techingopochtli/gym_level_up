import React, { createContext, useContext } from 'react';
import { useAuthStore } from '../api/authStore';

export const AuthContext = createContext();

export function AuthProvider({ children }) {
  const authStore = useAuthStore();

  return (
    <AuthContext.Provider value={authStore}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
}
