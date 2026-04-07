import whisper

model = whisper.load_model("base")

def transcribe_audio(file):
    result = model.transcribe(file)
    return result["text"]