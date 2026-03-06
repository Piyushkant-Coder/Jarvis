# Jarvis - Voice-Activated AI Assistant

A personal AI assistant inspired by Iron Man's Jarvis. Activate with your voice, ask questions, and get spoken responses.

## Features

- **Wake Word Detection** - Say "Jarvis" to activate (powered by Porcupine)
- **Speech-to-Text** - Transcribes your voice using OpenAI Whisper (runs locally)
- **AI Responses** - Powered by LLaMA 3.2 via Ollama (runs locally)
- **Text-to-Speech** - Speaks responses using pyttsx3

## Requirements

- Python 3.11+
- [Ollama](https://ollama.ai/) with `llama3.2` model installed
- [Picovoice](https://console.picovoice.ai/) API key (free tier available)
- Microphone

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/Jarvis.git
   cd Jarvis
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Install Ollama and pull the model:
   ```bash
   ollama pull llama3.2
   ```

5. Get your free Picovoice API key from [console.picovoice.ai](https://console.picovoice.ai/)

6. Set the environment variable:
   ```bash
   # Windows PowerShell
   $env:PICOVOICE_KEY = "your-api-key-here"
   
   # Linux/Mac
   export PICOVOICE_KEY="your-api-key-here"
   ```

## Usage

1. Start Ollama (if not running):
   ```bash
   ollama serve
   ```

2. Run Jarvis:
   ```bash
   python jarvis.py
   ```

3. Say "Jarvis" to activate, then speak your command

4. Press `Ctrl+C` to exit

## License

MIT
