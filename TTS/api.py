from fastapi import FastAPI, Query
from fastapi.responses import FileResponse
import os
from pathlib import Path
from piper_tts import PiperTTS   # your wrapper class

app = FastAPI(title="Piper TTS API")

# Initialize once when the server starts
tts = PiperTTS(
    piper_exe_path=r"D:\Workspace\piper\piper.exe",
    model_path=r"D:\Workspace\piper\en_US-lessac-medium.onnx"
)

@app.get("/speak")
async def speak(text: str = Query(..., min_length=1, description="Text to convert to speech")):
    if not text.strip():
        return {"error": "Text is empty"}

    output_file = "temp_speech.wav"
    
    # Generate the audio using your wrapper
    tts.speak(text, output_file)
    
    # Return the file so other devices can download or play it
    return FileResponse(
        path=output_file,
        media_type="audio/wav",
        filename="speech.wav",           # This name appears when downloading
        headers={"Cache-Control": "no-cache"}  # Optional: prevent old cached audio
    )

# Optional: Add a simple homepage to test easily
@app.get("/")
async def home():
    return {
        "message": "Piper TTS API is running!",
        "usage": "Go to /speak?text=Hello world"
    }