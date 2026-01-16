import requests
import time

BASE_URL = "http://127.0.0.1:8000/synthesize"

test_phrases = [
    "I am absolutely thrilled with this result, it's a dream come true!",
    "This is so frustrating, nothing ever works when I need it to.",
    "I'm feeling quite sad today, everything feels a bit heavy.",
    "The weather is clear and the temperature is twenty degrees."
]

print("--- Starting Empathy Engine Batch Test ---")

for phrase in test_phrases:
    print(f"\nProcessing: '{phrase}'")
    response = requests.post(BASE_URL, json={"text": phrase})
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Emotion Detected: {data['emotion'].upper()} (Confidence: {data['confidence']})")
        print(f"📁 Audio Saved to: {data['output_file']}")
    else:
        print(f"❌ Error: {response.text}")
    
    time.sleep(1) # Small pause for the TTS engine

print("\n--- Batch Test Complete ---")