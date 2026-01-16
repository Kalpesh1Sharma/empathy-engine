from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from app.engine import EmpathyEngine
import os

app = FastAPI(title="The Empathy Engine")
templates = Jinja2Templates(directory="templates")
engine = EmpathyEngine()

class SpeechRequest(BaseModel):
    text: str

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/synthesize")
async def synthesize(request: SpeechRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")

    # Analyze with sarcasm override
    emotion, score = engine.analyze_emotion(request.text)
    
    # Generate high-quality neural audio
    filename = await engine.text_to_speech(request.text, emotion, score)
    
    return {
        "emotion": emotion, 
        "confidence": score, 
        "filename": filename
    }

@app.get("/audio/{filename}")
async def get_audio(filename: str):
    file_path = os.path.join("outputs", filename)
    if os.path.exists(file_path):
        return FileResponse(file_path)
    raise HTTPException(status_code=404, detail="File not found")