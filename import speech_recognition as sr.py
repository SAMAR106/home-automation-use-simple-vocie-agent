import speech_recognition as sr
import pyttsx3
import os
import webbrowser

# Voice Engine
engine = pyttsx3.init()

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

# Listen
def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        speak("Listening...")
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        command = command.lower()
        print("You:", command)
        return command
    except:
        speak("Sorry, say again")
        return ""

# Start
speak("Hello boss, Jarvis is ready")

while True:
    cmd = take_command()

    if "open chrome" in cmd:
        speak("Opening Chrome")
        os.system("start chrome")

    elif "open notepad" in cmd:
        speak("Opening Notepad")
        os.system("start notepad")

    elif "open youtube" in cmd:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "open google" in cmd:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "stop jarvis" in cmd:
        speak("Goodbye boss")
        break