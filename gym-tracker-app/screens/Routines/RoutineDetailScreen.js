import React, { useState, useEffect } from 'react';
import {
  View,
  Text,
  StyleSheet,
  ActivityIndicator,
  FlatList,
  TouchableOpacity,
} from 'react-native';
import client from '../../api/client';

export default function RoutineDetailScreen({ route }) {
  const { id } = route.params;
  const [routine, setRoutine] = useState(null);
  const [exercises, setExercises] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadRoutine();
  }, []);

  const loadRoutine = async () => {
    try {
      const response = await client.get(`/routines/${id}`);
      setRoutine(response.data);

      if (response.data.exercises_ids.length > 0) {
        const exercisesResponse = await client.get('/exercises');
        const filtered = exercisesResponse.data.filter((ex) =>
          response.data.exercises_ids.includes(ex.id)
        );
        setExercises(filtered);
      }
    } catch (error) {
      console.error('Error loading routine:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <ActivityIndicator size="large" style={styles.center} />;
  }

  return (
    <View style={styles.container}>
      <Text style={styles.title}>{routine?.name}</Text>

      <Text style={styles.sectionTitle}>Exercises</Text>

      <FlatList
        scrollEnabled={false}
        data={exercises}
        keyExtractor={(item) => item.id.toString()}
        renderItem={({ item }) => (
          <View style={styles.exerciseCard}>
            <Text style={styles.exerciseName}>{item.name}</Text>
            <Text style={styles.exerciseDetail}>
              {item.default_sets} sets x {item.default_reps} reps
            </Text>
            <Text style={styles.muscleGroup}>{item.muscle_group}</Text>
          </View>
        )}
      />

      <TouchableOpacity style={styles.startButton}>
        <Text style={styles.startButtonText}>Start This Routine</Text>
      </TouchableOpacity>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    padding: 15,
    backgroundColor: '#fff',
  },
  title: {
    fontSize: 24,
    fontWeight: 'bold',
    marginBottom: 20,
  },
  sectionTitle: {
    fontSize: 16,
    fontWeight: 'bold',
    marginBottom: 10,
  },
  exerciseCard: {
    backgroundColor: '#f5f5f5',
    padding: 12,
    borderRadius: 8,
    marginBottom: 10,
  },
  exerciseName: {
    fontSize: 14,
    fontWeight: 'bold',
    marginBottom: 4,
  },
  exerciseDetail: {
    fontSize: 12,
    color: '#666',
    marginBottom: 4,
  },
  muscleGroup: {
    fontSize: 11,
    color: '#999',
  },
  startButton: {
    backgroundColor: '#007AFF',
    padding: 15,
    borderRadius: 8,
    alignItems: 'center',
    marginTop: 20,
  },
  startButtonText: {
    color: '#fff',
    fontSize: 16,
    fontWeight: 'bold',
  },
  center: {
    flex: 1,
    justifyContent: 'center',
  },
});
