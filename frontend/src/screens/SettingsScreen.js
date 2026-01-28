import React, { useEffect, useState, useContext } from 'react';
import { View, Text, Button, StyleSheet, ActivityIndicator, Alert } from 'react-native';
import * as SecureStore from 'expo-secure-store';
import api from '../api/apiService';
import { AuthContext } from '../context/AuthContext';

const SettingsScreen = ({ navigation }) => {
    const [user, setUser] = useState(null);
    const [loading, setLoading] = useState(true);
    const { signOut } = useContext(AuthContext);

    useEffect(() => {
        fetchProfile();
    }, []);

    const fetchProfile = async () => {
        try {
            const response = await api.get('/auth/me');
            setUser(response.data);
        } catch (error) {
            console.error('Failed to fetch profile:', error);
            if (error.response) {
                console.error('Error Data:', error.response.data);
                console.error('Error Status:', error.response.status);
            } else if (error.request) {
                console.error('No response received from server. Is the backend running?');
            } else {
                console.error('Error Message:', error.message);
            }
        } finally {
            setLoading(false);
        }
    };

    const handleLogout = async () => {
        await signOut();
        Alert.alert('Logged Out', 'You have been logged out.');
    };

    if (loading) {
        return <ActivityIndicator size="large" color="#0000ff" style={styles.loader} />;
    }

    return (
        <View style={styles.container}>
            <Text style={styles.title}>Settings</Text>
            {user && (
                <View style={styles.profileInfo}>
                    <Text style={styles.label}>Name: {user.name}</Text>
                    <Text style={styles.label}>Email: {user.email}</Text>
                </View>
            )}
            <Button title="Logout" onPress={handleLogout} color="red" />
        </View>
    );
};

const styles = StyleSheet.create({
    container: { flex: 1, padding: 20, backgroundColor: '#fff' },
    title: { fontSize: 24, fontWeight: 'bold', marginBottom: 20 },
    profileInfo: { marginBottom: 30 },
    label: { fontSize: 18, marginBottom: 10 },
    loader: { flex: 1, justifyContent: 'center' }
});

export default SettingsScreen;
