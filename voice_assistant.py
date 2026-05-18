import sounddevice as sd
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import numpy as np

# Initialize TTS engine
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

recognizer = sr.Recognizer()

def take_command():
    """Capture voice using sounddevice (NO PyAudio needed)"""
    try:
        speak("Listening...")

        duration = 5  # seconds recording
        fs = 16000

        print("Recording audio...")
        audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
        sd.wait()

        audio_bytes = audio.tobytes()
        audio_data = sr.AudioData(audio_bytes, fs, 2)

        print("Recognizing...")

        query = recognizer.recognize_google(audio_data)
        print("You said:", query)
        return query.lower()

    except sr.UnknownValueError:
        speak("Sorry, I could not understand.")
        return "none"

    except Exception as e:
        speak("Error occurred in speech recognition.")
        return "none"

def wish_me():
    hour = int(datetime.datetime.now().hour)

    if hour < 12:
        speak("Good Morning!")
    elif hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")

    speak("I am your Voice Assistant. How can I help you?")

def run_assistant():
    wish_me()

    while True:
        query = take_command()

        if query == "none":
            continue

        if "time" in query:
            time_now = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {time_now}")

        elif "open youtube" in query:
            speak("Opening YouTube")
            webbrowser.open("https://youtube.com")

        elif "open google" in query:
            speak("Opening Google")
            webbrowser.open("https://google.com")

        elif "hello" in query:
            speak("Hello! How are you?")

        elif "exit" in query or "stop" in query or "bye" in query or "goodbye" in query:
            speak("Goodbye! Have a great day ahead.")
            break

        else:
            speak("I did not understand that command.")

if __name__ == "__main__":
    run_assistant()