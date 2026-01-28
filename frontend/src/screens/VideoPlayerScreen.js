import React, { useEffect, useState } from 'react';
import { View, Text, StyleSheet, ActivityIndicator, Alert } from 'react-native';
import { useVideoPlayer, VideoView } from 'expo-video';
import api from '../api/apiService';

const VideoPlayerScreen = ({ route }) => {
    const { videoId, playbackToken } = route.params;
    const [streamUrl, setStreamUrl] = useState(null);
    const [loading, setLoading] = useState(true);

    const player = useVideoPlayer(null, (p) => {
        p.loop = false;
    });

    useEffect(() => {
        console.log('VideoPlayerScreen v2 Loaded - Time:', new Date().toLocaleTimeString());
        getStreamUrl();
        trackWatch();
    }, []);

    useEffect(() => {
        if (!player) return;

        const errorSubscription = player.addListener('error', (error) => {
            console.error('Player error event:', error);
            Alert.alert('Playback Error', 'The video could not be played. ' + (error.message || 'Check your internet connection.'));
        });

        const statusSubscription = player.addListener('statusChange', (status) => {
            console.log('Player status changed:', status);
        });

        const playbackSubscription = player.addListener('playingChange', (isPlaying) => {
            console.log('Playing status changed:', isPlaying);
        });

        return () => {
            errorSubscription.remove();
            statusSubscription.remove();
            playbackSubscription.remove();
        };
    }, [player]);

    useEffect(() => {
        const updatePlayer = async () => {
            if (streamUrl && player) {
                console.log('Replacing player source with:', streamUrl.substring(0, 50) + '...');
                try {
                    // replaceAsync is recommended for SDK 54+ to avoid UI freezes
                    await player.replace(streamUrl);
                    player.play();
                } catch (err) {
                    console.error('Error replacing source:', err);
                }
            }
        };
        updatePlayer();
    }, [streamUrl, player]);

    const getStreamUrl = async () => {
        try {
            console.log(`Fetching stream for ${videoId} with token ${playbackToken}`);
            const response = await api.get(`/video/${videoId}/stream`, {
                params: { token: playbackToken }
            });
            console.log('Stream URL received:', response.data.stream_url);
            setStreamUrl(response.data.stream_url);
        } catch (error) {
            console.error('Failed to load video stream', error);
            if (error.response) {
                console.error('Error Status:', error.response.status);
                console.error('Error Data:', error.response.data);
            }
            Alert.alert('Error', 'Failed to load video stream');
        } finally {
            setLoading(false);
        }
    };

    const trackWatch = async () => {
        try {
            await api.post(`/video/${videoId}/track`);
        } catch (error) {
            console.log('Failed to track watch history', error);
        }
    };

    if (loading) {
        return <ActivityIndicator size="large" color="#0000ff" style={styles.loader} />;
    }

    return (
        <View style={styles.container}>
            {streamUrl ? (
                <VideoView
                    style={styles.video}
                    player={player}
                    allowsPictureInPicture
                    nativeControls={true}
                />
            ) : (
                <Text style={styles.errorText}>Unable to load stream URL</Text>
            )}
        </View>
    );
};

const styles = StyleSheet.create({
    container: { flex: 1, backgroundColor: '#000', justifyContent: 'center' },
    video: { width: '100%', height: 300 },
    loader: { flex: 1, justifyContent: 'center', backgroundColor: '#000' },
    errorText: { color: '#fff', textAlign: 'center' }
});

export default VideoPlayerScreen;
