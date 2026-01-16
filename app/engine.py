import edge_tts
import os
import time
import asyncio
from transformers import pipeline
from app.config import EMOTION_CONFIG

class EmpathyEngine:
    def __init__(self):
        # Detects 7 granular emotions: joy, sadness, anger, fear, surprise, disgust, neutral
        self.classifier = pipeline(
            "text-classification", 
            model="j-hartmann/emotion-english-distilroberta-base"
        )
        self.output_dir = "outputs"
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def _apply_guardrails(self, text, emotion, confidence):
        """
        Interprets subtle vocal cues to build rapport by catching sarcasm.
        """
        text_lower = text.lower()
        sarcastic_phrases = ["oh great", "genius", "whatever", "just what i wanted"]
        
        # If model is unsure (low confidence) and sees sarcastic markers, revert to neutral
        if emotion == "joy" and confidence < 0.55:
            if any(phrase in text_lower for phrase in sarcastic_phrases):
                return "neutral", 0.5
        return emotion, confidence

    def analyze_emotion(self, text: str):
        result = self.classifier(text)[0]
        emotion, confidence = self._apply_guardrails(text, result['label'], result['score'])
        return emotion, confidence

    async def text_to_speech(self, text: str, emotion: str, confidence: float):
        filename = f"voice_{emotion}_{int(time.time())}.mp3"
        filepath = os.path.join(self.output_dir, filename)
        
        config = EMOTION_CONFIG.get(emotion, EMOTION_CONFIG["neutral"])
        
        # --- Intensity Scaling ---
        # Mathematical modulation based on AI confidence
        base_rate_val = int(config['base_rate'].replace('%', ''))
        # Boost rate by up to 20% extra if confidence is very high
        intensity_boost = int((confidence - 0.5) * 40) 
        final_rate = f"{base_rate_val + intensity_boost:+d}%"
        
        # --- SSML Integration via edge-tts ---
        # Controls prosody (rate/pitch) for human-like output
        communicate = edge_tts.Communicate(
            text, 
            config['voice'], 
            rate=final_rate, 
            pitch=config['base_pitch']
        )
        await communicate.save(filepath)
        
        return filename