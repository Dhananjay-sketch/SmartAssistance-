import sounddevice as sd
from scipy.io.wavfile import write
import speech_recognition as sr
import pyttsx3
import re

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def record_voice(file="voice.wav", duration=6):
    fs = 44100
    speak("Speak your route, like navigate from E C E block to main gate")
    print("🎤 Listening for 6 seconds...")
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
    sd.wait()
    write(file, fs, audio)
    print("✅ Audio recorded")

def speech_to_text(file="voice.wav"):
    recog = sr.Recognizer()
    with sr.AudioFile(file) as src:
        audio = recog.record(src)
    try:
        text = recog.recognize_google(audio)
        print("🗣️ You said:", text)
        return text.lower()
    except:
        print("❌ Could not understand")
        speak("Could not understand, try again")
        return ""

# campus keyword mapping
keyword_map = {
    "easy block": "ECEBlock",
    "ece block": "ECEBlock",
    "ece": "ECEBlock",

    "c block": "CSEBlock",
    "cse block": "CSEBlock",
    "computer block": "CSEBlock",

    "canteen": "Canteen",
    "main gate": "MainGate",
    "gate": "MainGate",

    "civil block": "CivilBlock",
    "civil": "CivilBlock",

    "mechanical block": "MechanicalBlock",
    "mechanical": "MechanicalBlock"
}

def extract_locations(text, campus_locations):
    start = goal = None
    for phrase, node in keyword_map.items():
        if phrase in text:
            if not start:
                start = node
            else:
                goal = node
    
    return start, goal
