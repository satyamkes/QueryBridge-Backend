import os
import requests
from dotenv import load_dotenv
load_dotenv()

OLLAMA_URL=os.getenv("OLLAMA_URL","http://localhost:11434")
OLLAMA_MODEL=os.getenv("OLLAMA_MODEL","llama3")

def generate_answer(prompt):
    response = requests.post(
        f"{OLLAMA_URL}/api/generate",
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )
    response.raise_for_status()
    return response.json().get("response","")
