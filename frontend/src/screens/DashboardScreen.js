import React, { useEffect, useState } from 'react';
import { View, Text, FlatList, Image, TouchableOpacity, StyleSheet, ActivityIndicator } from 'react-native';
import api from '../api/apiService';

const DashboardScreen = ({ navigation }) => {
    const [videos, setVideos] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        fetchVideos();
    }, []);

    const fetchVideos = async () => {
        try {
            const response = await api.get('/dashboard');
            setVideos(response.data);
        } catch (error) {
            console.error('Failed to fetch videos:', error);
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

    const renderVideoItem = ({ item }) => (
        <TouchableOpacity
            style={styles.videoCard}
            onPress={() => navigation.navigate('VideoPlayer', { videoId: item.id, playbackToken: item.playback_token })}
        >
            <Image source={{ uri: item.thumbnail_url }} style={styles.thumbnail} />
            <View style={styles.info}>
                <Text style={styles.videoTitle}>{item.title}</Text>
                <Text style={styles.videoDesc} numberOfLines={2}>{item.description}</Text>
            </View>
        </TouchableOpacity>
    );

    if (loading) {
        return <ActivityIndicator size="large" color="#0000ff" style={styles.loader} />;
    }

    return (
        <View style={styles.container}>
            <View style={styles.header}>
                <Text style={styles.headerTitle}>Curated Videos</Text>
                <TouchableOpacity onPress={() => navigation.navigate('Settings')}>
                    <Text style={styles.settingsLink}>Settings</Text>
                </TouchableOpacity>
            </View>
            <FlatList
                data={videos}
                renderItem={renderVideoItem}
                keyExtractor={(item) => item.id}
                contentContainerStyle={styles.list}
            />
        </View>
    );
};

const styles = StyleSheet.create({
    container: { flex: 1, backgroundColor: '#f5f5f5' },
    header: { flexDirection: 'row', justifyContent: 'space-between', padding: 20, backgroundColor: '#fff', alignItems: 'center' },
    headerTitle: { fontSize: 20, fontWeight: 'bold' },
    settingsLink: { color: 'blue' },
    list: { padding: 15 },
    videoCard: { backgroundColor: '#fff', marginBottom: 20, borderRadius: 10, overflow: 'hidden', elevation: 3 },
    thumbnail: { width: '100%', height: 200 },
    info: { padding: 13 },
    videoTitle: { fontSize: 18, fontWeight: 'bold', marginBottom: 5 },
    videoDesc: { fontSize: 14, color: '#666' },
    loader: { flex: 1, justifyContent: 'center' }
});

export default DashboardScreen;
