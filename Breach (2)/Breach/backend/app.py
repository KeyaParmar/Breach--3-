from fastapi import FastAPI, UploadFile, File
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import shutil
import os

from backend.speech_to_text import convert_audio_to_text
from backend.sentiment import analyze_sentiment
from backend.summarizer import summarize_text

app = FastAPI()

# Serve static files (JS, CSS)
app.mount("/static", StaticFiles(directory="frontend"), name="static")


# Homepage
@app.get("/")
def home():
    return FileResponse("frontend/index.html")


# Meetings page
@app.get("/meetings.html")
def meetings():
    return FileResponse("frontend/meetings.html")


# API for meeting analysis
@app.post("/analyze-meeting")
async def analyze_meeting(audio: UploadFile = File(...)):

    file_path = f"temp_{audio.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(audio.file, buffer)

    transcript = convert_audio_to_text(file_path)
    sentiment = analyze_sentiment(transcript)
    summary = summarize_text(transcript)

    os.remove(file_path)

    return {
        "transcript": transcript,
        "sentiment": sentiment,
        "summary": summary
    }