import React, { useState, useEffect } from 'react';
import {
  View,
  Text,
  StyleSheet,
  TouchableOpacity,
  FlatList,
  ActivityIndicator,
  Alert,
} from 'react-native';
import client from '../../api/client';

export default function RoutinesListScreen({ navigation }) {
  const [routines, setRoutines] = useState([]);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  useEffect(() => {
    loadRoutines();
    const unsubscribe = navigation.addListener('focus', () => {
      loadRoutines();
    });
    return unsubscribe;
  }, [navigation]);

  const loadRoutines = async () => {
    try {
      const response = await client.get('/routines');
      setRoutines(response.data);
    } catch (error) {
      Alert.alert('Error', 'Failed to load routines');
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  };

  const onRefresh = () => {
    setRefreshing(true);
    loadRoutines();
  };

  const handleDeleteRoutine = async (routineId) => {
    Alert.alert('Delete Routine', 'Are you sure?', [
      { text: 'Cancel', style: 'cancel' },
      {
        text: 'Delete',
        style: 'destructive',
        onPress: async () => {
          try {
            await client.delete(`/routines/${routineId}`);
            loadRoutines();
          } catch (error) {
            Alert.alert('Error', 'Failed to delete routine');
          }
        },
      },
    ]);
  };

  if (loading) {
    return <ActivityIndicator size="large" style={styles.center} />;
  }

  return (
    <View style={styles.container}>
      <FlatList
        data={routines}
        keyExtractor={(item) => item.id.toString()}
        renderItem={({ item }) => (
          <View style={styles.routineCard}>
            <TouchableOpacity
              style={styles.routineInfo}
              onPress={() => navigation.navigate('RoutineDetail', { id: item.id })}
            >
              <Text style={styles.routineName}>{item.name}</Text>
              <Text style={styles.exerciseCount}>
                {item.exercises_ids.length} exercises
              </Text>
            </TouchableOpacity>
            <TouchableOpacity onPress={() => handleDeleteRoutine(item.id)}>
              <Text style={styles.deleteButton}>Delete</Text>
            </TouchableOpacity>
          </View>
        )}
        onRefresh={onRefresh}
        refreshing={refreshing}
        ListEmptyComponent={
          <Text style={styles.emptyText}>No routines yet</Text>
        }
      />

      <TouchableOpacity
        style={styles.createButton}
        onPress={() => navigation.navigate('CreateRoutine')}
      >
        <Text style={styles.createButtonText}>+ Create Routine</Text>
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
  routineCard: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    backgroundColor: '#f5f5f5',
    padding: 15,
    borderRadius: 8,
    marginBottom: 10,
  },
  routineInfo: {
    flex: 1,
  },
  routineName: {
    fontSize: 16,
    fontWeight: 'bold',
    marginBottom: 5,
  },
  exerciseCount: {
    fontSize: 12,
    color: '#666',
  },
  deleteButton: {
    color: '#FF3B30',
    fontWeight: 'bold',
  },
  createButton: {
    backgroundColor: '#007AFF',
    padding: 15,
    borderRadius: 8,
    alignItems: 'center',
  },
  createButtonText: {
    color: '#fff',
    fontSize: 16,
    fontWeight: 'bold',
  },
  emptyText: {
    textAlign: 'center',
    color: '#999',
    marginTop: 50,
  },
  center: {
    flex: 1,
    justifyContent: 'center',
  },
});
