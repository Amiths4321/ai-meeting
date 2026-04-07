import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def analyze_meeting(text):

    prompt = f"""
Analyze this meeting transcript:

{text}

Give:
1. Summary
2. Key points
3. Action items
"""

    res = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    return res.json()["response"]