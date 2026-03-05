import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def generate_section(prompt):
    try:
        response = requests.post(OLLAMA_URL, json={   #bu post sorgusunu ollama serverine gonderir, json formatinda data gonderilir
            "model": "llama3",
            "prompt": prompt,
            "stream": False  #model tam cavabi hazir edenden sonra qaytarir, true olsa, cavabi parcalara bolerek qaytarir,gpt kimi
        })
        return response.json()["response"]
    except Exception as e:
        print(f"Error connecting to Ollama: {e}")
        return None