import React, { useState } from 'react';
import {
  View,
  Text,
  StyleSheet,
  TouchableOpacity,
  ScrollView,
  TextInput,
  Alert,
} from 'react-native';
import client from '../../api/client';

export default function WorkoutScreen() {
  const [exercises, setExercises] = useState([]);
  const [routineId, setRoutineId] = useState(null);

  const startWorkout = async () => {
    if (!routineId) {
      Alert.alert('Error', 'Please select a routine');
      return;
    }

    try {
      const response = await client.post('/workouts', {
        routine_id: parseInt(routineId),
      });
      Alert.alert('Success', 'Workout started!');
    } catch (error) {
      Alert.alert('Error', 'Failed to start workout');
    }
  };

  return (
    <ScrollView style={styles.container}>
      <Text style={styles.title}>Start Workout</Text>

      <TextInput
        style={styles.input}
        placeholder="Routine ID"
        value={routineId}
        onChangeText={setRoutineId}
        keyboardType="number-pad"
      />

      <TouchableOpacity style={styles.button} onPress={startWorkout}>
        <Text style={styles.buttonText}>Start</Text>
      </TouchableOpacity>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    padding: 20,
    backgroundColor: '#fff',
  },
  title: {
    fontSize: 24,
    fontWeight: 'bold',
    marginBottom: 20,
  },
  input: {
    borderWidth: 1,
    borderColor: '#ddd',
    padding: 12,
    marginBottom: 15,
    borderRadius: 8,
    backgroundColor: '#f5f5f5',
  },
  button: {
    backgroundColor: '#007AFF',
    padding: 15,
    borderRadius: 8,
    alignItems: 'center',
  },
  buttonText: {
    color: '#fff',
    fontSize: 16,
    fontWeight: 'bold',
  },
});
