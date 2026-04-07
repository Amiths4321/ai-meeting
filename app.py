from fastapi import FastAPI, UploadFile, File
from transcribe import transcribe_audio
from agent import analyze_meeting

app = FastAPI()

@app.post("/process-meeting")
async def process(file: UploadFile = File(...)):
    with open(file.filename, "wb") as f:
        f.write(await file.read())

    text = transcribe_audio(file.filename)
    analysis = analyze_meeting(text)

    return {
        "transcript": text,
        "analysis": analysis
    }