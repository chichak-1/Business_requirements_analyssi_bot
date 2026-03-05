# BOT for Business requirements analysis
A business document generator that reads PDF/DOCX/TXT files and generates business document sections using Ollama AI.

## Setup
1. Install Ollama and pull a model: `ollama pull llama3`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `uvicorn main:app --reload`
4. Open `http://localhost:8000`