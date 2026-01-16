# app/config.py

EMOTION_CONFIG = {
    "joy": {"rate": 210, "volume": 1.0, "label": "Excited/Happy"},
    "sadness": {"rate": 125, "volume": 0.6, "label": "Somber/Sad"},
    "anger": {"rate": 240, "volume": 1.0, "label": "Frustrated/Angry"},
    "fear": {"rate": 225, "volume": 0.8, "label": "Anxious/Fearful"},
    "neutral": {"rate": 175, "volume": 0.8, "label": "Balanced/Neutral"}
}# app/config.py

EMOTION_CONFIG = {
    "joy": {
        "voice": "en-US-GuyNeural",
        "base_rate": "+20%",
        "base_pitch": "+10Hz",
        "ssml_style": "cheerful"
    },
    "sadness": {
        "voice": "en-US-JennyNeural",
        "base_rate": "-20%",
        "base_pitch": "-5Hz",
        "ssml_style": "sad"
    },
    "anger": {
        "voice": "en-US-GuyNeural",
        "base_rate": "+40%",
        "base_pitch": "+15Hz",
        "ssml_style": "angry"
    },
    "fear": {
        "voice": "en-US-JennyNeural",
        "base_rate": "+30%",
        "base_pitch": "+5Hz",
        "ssml_style": "terrified"
    },
    "surprise": {
        "voice": "en-US-GuyNeural",
        "base_rate": "+25%",
        "base_pitch": "+12Hz",
        "ssml_style": "excited"
    },
    "disgust": {
        "voice": "en-US-JennyNeural",
        "base_rate": "-10%",
        "base_pitch": "-2Hz",
        "ssml_style": "unfriendly"
    },
    "neutral": {
        "voice": "en-US-JennyNeural",
        "base_rate": "+0%",
        "base_pitch": "+0Hz",
        "ssml_style": "chat"
    }
}