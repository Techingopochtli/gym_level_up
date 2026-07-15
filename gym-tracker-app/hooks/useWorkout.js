import { useState } from 'react';
import client from '../api/client';

export function useWorkout() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const startWorkout = async (routineId) => {
    setLoading(true);
    setError(null);
    try {
      const response = await client.post('/workouts', {
        routine_id: routineId,
      });
      return response.data;
    } catch (err) {
      setError(err.message);
      throw err;
    } finally {
      setLoading(false);
    }
  };

  const getWorkout = async (workoutId) => {
    setLoading(true);
    setError(null);
    try {
      const response = await client.get(`/workouts/${workoutId}`);
      return response.data;
    } catch (err) {
      setError(err.message);
      throw err;
    } finally {
      setLoading(false);
    }
  };

  const updateWorkout = async (workoutId, data) => {
    setLoading(true);
    setError(null);
    try {
      const response = await client.put(`/workouts/${workoutId}`, data);
      return response.data;
    } catch (err) {
      setError(err.message);
      throw err;
    } finally {
      setLoading(false);
    }
  };

  const getWorkoutHistory = async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await client.get('/workouts/history/all');
      return response.data;
    } catch (err) {
      setError(err.message);
      throw err;
    } finally {
      setLoading(false);
    }
  };

  return {
    loading,
    error,
    startWorkout,
    getWorkout,
    updateWorkout,
    getWorkoutHistory,
  };
}
