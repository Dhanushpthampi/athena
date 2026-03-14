import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "dolphin-llama3"

def ask_llm(prompt: str):

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)

    if response.status_code != 200:
        return "Error contacting model"

    data = response.json()

    return data["response"]