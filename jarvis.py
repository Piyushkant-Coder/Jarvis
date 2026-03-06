"""
Jarvis - A voice-activated AI assistant
Uses Porcupine for wake word detection, Whisper for speech-to-text,
Ollama (LLaMA) for responses, and pyttsx3 for text-to-speech.
"""

import os
import struct
import time

import numpy as np
import pyaudio
import pyttsx3
import pvporcupine
import requests
import sounddevice as sd
import whisper

# Configuration
PICOVOICE_KEY = os.environ.get("PICOVOICE_KEY", "your-api-key-here")
OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3.2"
SYSTEM_PROMPT = "You are Jarvis, a highly intelligent personal AI assistant. Be concise and helpful."

# Load Whisper model at startup
whisper_model = whisper.load_model("base")


def speak(text):
    """Convert text to speech using pyttsx3."""
    print(f"\nJarvis: {text}\n")
    time.sleep(0.5)  # Small delay to avoid audio conflicts with pyaudio
    
    engine = pyttsx3.init()
    engine.setProperty("rate", 175)
    engine.setProperty("volume", 1.0)
    engine.say(text)
    engine.runAndWait()
    engine.stop()


def listen(duration=5):
    """Record audio and transcribe using Whisper."""
    print("🎤 Listening... (speak now!)")
    
    sample_rate = 16000
    audio = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="float32")
    sd.wait()
    
    audio = np.squeeze(audio)
    result = whisper_model.transcribe(audio, fp16=False)
    return result["text"].strip()


def ask_ollama(user_input):
    """Send a prompt to Ollama and get a response."""
    prompt = f"{SYSTEM_PROMPT}\n\nUser: {user_input}\nJarvis:"
    
    response = requests.post(OLLAMA_URL, json={
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False
    })
    return response.json()["response"]


def create_wake_word_detector():
    """Initialize Porcupine wake word detection."""
    porcupine = pvporcupine.create(
        access_key=PICOVOICE_KEY,
        keywords=["jarvis"]
    )
    
    pa = pyaudio.PyAudio()
    stream = pa.open(
        rate=porcupine.sample_rate,
        channels=1,
        format=pyaudio.paInt16,
        input=True,
        frames_per_buffer=porcupine.frame_length
    )
    
    return porcupine, pa, stream


def main():
    """Main loop: listen for wake word, process voice commands."""
    porcupine, pa, audio_stream = create_wake_word_detector()
    
    speak("Jarvis online and waiting, sir.")
    print("👂 Say 'Jarvis' to activate...\n")
    
    try:
        while True:
            # Read audio frame and check for wake word
            pcm = audio_stream.read(porcupine.frame_length)
            pcm = struct.unpack_from("h" * porcupine.frame_length, pcm)
            
            if porcupine.process(pcm) >= 0:
                speak("Yes sir?")
                
                user_speech = listen()
                print(f"You said: {user_speech}")
                
                reply = ask_ollama(user_speech)
                speak(reply)
                
                print("👂 Say 'Jarvis' to activate...\n")
    
    except KeyboardInterrupt:
        speak("Shutting down. Goodbye sir.")
    
    finally:
        audio_stream.close()
        pa.terminate()
        porcupine.delete()


if __name__ == "__main__":
    main()