# 🎙️ The Empathy Engine: Expressive AI Voice Synthesis

**The Empathy Engine** is a sophisticated service designed to bridge the "uncanny valley" in AI-driven communication. By dynamically modulating vocal characteristics based on deep emotional analysis, this engine transforms robotic text-to-speech into human-like, emotionally resonant audio.

## 🚀 Key Features & Bonus Objectives
- **Granular Emotion Detection:** Beyond basic sentiment, detecting 7 nuanced emotional states.
- **Dynamic Intensity Scaling:** Mathematical modulation of speech rate based on AI confidence.
- **SSML-Driven Synthesis:** High-fidelity prosody control (Rate/Pitch) via Neural voices.
- **Sarcasm Guardrail:** Heuristic logic to neutralize sarcasm and maintain trust.
- **Web Interface:** A responsive FastAPI & Tailwind CSS dashboard for real-time testing.

---

## 🛠️ Technical Stack
- **Backend:** Python 3.10+, FastAPI
- **Emotion Engine:** Hugging Face Transformers (`distilroberta-base`)
- **TTS Provider:** `edge-tts` (Microsoft Neural Voices)
- **Frontend:** HTML5, JavaScript, Tailwind CSS

---
 
 ## ⚙️ Installation & Setup 
 ### 1. **Clone the Repository**
 ```bash
 git clone <your-repository-url>
 cd empathy-engine
 ```

### 2. **Environment Configuration**
Create a virtual environment and install the required dependencies:
```Bash
python -m venv venv
# Windows
.\venv\Scripts\activate
# Mac/Linux
source venv/bin/activate

pip install -r requirements.txt
```
### 3. **Running the Application**
Start the FastAPI server using Uvicorn:
```Bash
python -m uvicorn app.main:app --reload
```
Once started, open your browser and navigate to: http://127.0.0.1:8000

# 🧠 Design Choices & Logic Mapping
## Emotion-to-Voice Mapping
The core of the engine lies in the app/config.py logic, which maps detected emotions to specific vocal configurations:
| Detected Emotion | Neural Voice | Base Rate | Base Pitch | Rationale |
|-----------------|-------------|-----------|------------|-----------|
| Joy             | GuyNeural   | +20%      | +10Hz      | High energy naturally increases tempo and pitch. |
| Sadness         | JennyNeural | -25%      | -5Hz       | Somber tones require a slower, lower delivery. |
| Anger           | GuyNeural   | +35%      | +15Hz      | Frustration results in rapid, forceful speech. |
| Neutral         | JennyNeural | +0%       | +0Hz       | A balanced baseline for objective information delivery. |

## 🌟 Bonus Objective: Intensity Scaling

Instead of static settings, the engine uses the model's **Confidence Score** to scale the degree of modulation:

```math
Final_Rate = Base_Rate + (Confidence - 0.5) × 40%
```
This ensures that subtle joy sounds pleasant, while extreme joy is delivered with high-energy speed and intensity.
 ## 🌟 Bonus Objective:
  Sarcasm GuardrailsTo prevent the "Uncanny Valley" effect where the AI sounds inappropriately happy in negative contexts (e.g., "Oh great, a flat tire"), I implemented a Heuristic Layer. If the model detects "Joy" with confidence below 55% alongside sarcastic markers, the engine automatically reverts to a Neutral vocal profile to maintain trust and rapport.
  # 📁 Project Structure
  ```Plaintext
  empathy-engine/
├── app/
│   ├── config.py    # Emotion-to-Voice mapping and configurations
│   ├── engine.py    # AI Classification and TTS Logic
│   └── main.py      # FastAPI Server and Routing
├── outputs/         # Directory for generated audio files (.mp3)
├── templates/       # Web UI (HTML/JS)
├── requirements.txt # Project dependencies
└── README.md        # Documentation
 ```

 ---

**Author:** Kalpesh Sharma
