import sounddevice as sd
from scipy.io.wavfile import write
import speech_recognition as sr
import pyttsx3

fs = 44100  # Hz
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen_voice():
    duration = 4  # seconds
    speak("Listening, please speak your route")
    print("🎙️ Recording...")

    recording = sd.rec(int(duration * fs), samplerate=fs, channels=2)
    sd.wait()
    write("input.wav", fs, recording)

    recognizer = sr.Recognizer()
    with sr.AudioFile("input.wav") as source:
        audio = recognizer.record(source)
    
    try:
        text = recognizer.recognize_google(audio)
        print("✅ You said:", text)
        speak("You said " + text)
        return text.lower()
    except:
        speak("Sorry, I couldn't understand.")
        return ""
