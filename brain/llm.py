import requests
import json
from brain.system_info import get_system_state

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "dolphin-llama3"


def ask_llm(prompt: str, mode: str = "execution"):
    system_state = get_system_state()

    if mode == "execution":
        full_prompt = f"""
    You are an expert assistant for an Arch Linux system.

    Important facts:
    - OS: Arch Linux
    - Package manager: pacman
    - Do NOT use apt, dpkg, yum, or dnf

    Current system state:
    {system_state}

    User request: {prompt}

    Respond ONLY in JSON:

    {{
    "command": "linux command",
    "explanation": "what it does"
    }}
    """
    elif mode == "chat":
        full_prompt = f"""
    You are a helpful AI assistant for a Linux user.

    You know the user’s system is Arch Linux (pacman), but only refer to system details if necessary.

    Answer the user’s question naturally, in plain text, and do NOT create JSON commands unless explicitly asked.

    System info (optional, do not act on it as commands):
    {system_state}

    User question: {prompt}
    """
    else:
        raise ValueError("Invalid mode")

    payload = {
        "model": MODEL,
        "prompt": full_prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)
    text = response.json()["response"]

    if mode == "execution":
        try:
            return json.loads(text)
        except:
            return {
                "command": "none",
                "explanation": text
            }
    else:
        return text








