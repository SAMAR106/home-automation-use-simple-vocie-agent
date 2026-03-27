import speech_recognition as sr
import pyttsx3
import os
import pywhatkit

# Text to Speech Engine
engine = pyttsx3.init()
engine.say("Hello, I am Jarvis. How can I help you?")
engine.runAndWait()

# Speak Function
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Listen Function
def take_command():
    listener = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        voice = listener.listen(source)
        command = listener.recognize_google(voice)
        command = command.lower()
        return command

# Main Loop
while True:
    command = take_command()
    print("You said:", command)

    if "open chrome" in command:
        speak("Opening Chrome")
        os.system("start chrome")

    elif "play song" in command:
        speak("Playing song on YouTube")
        pywhatkit.playonyt("Believer song")

    elif "open notepad" in command:
        speak("Opening Notepad")
        os.system("start notepad")

    elif "stop" in command:
        speak("Goodbye")
        break
        import speech_recognition as sr
import pyttsx3
import datetime
import os
import wikipedia
import pywhatkit
import pyautogui

# Voice Engine Setup
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

# Listen Function
def take_command():
    listener = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎙 Listening...")
        listener.adjust_for_ambient_noise(source)
        voice = listener.listen(source)

    try:
        command = listener.recognize_google(voice)
        command = command.lower()
        print("👉 You said:", command)
        return command
    except:
        return ""

# Jarvis Start
speak("Hello boss, I am Jarvis. How can I help you?")

# Main Loop
while True:
    command = take_command()

    # Open Apps
    if "open chrome" in command:
        speak("Opening Chrome")
        os.system("start chrome")

    elif "open notepad" in command:
        speak("Opening Notepad")
        os.system("start notepad")

    elif "open calculator" in command:
        speak("Opening Calculator")
        os.system("start calc")

    # YouTube Play
    elif "play" in command:
        song = command.replace("play", "")
        speak("Playing " + song)
        pywhatkit.playonyt(song)

    # Google Search
    elif "search" in command:
        query = command.replace("search", "")
        speak("Searching " + query)
        pywhatkit.search(query)

    # Wikipedia Info
    elif "who is" in command or "what is" in command:
        info = wikipedia.summary(command, 2)
        speak(info)

    # Time
    elif "time" in command:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speak("Current time is " + time)

    # Screenshot
    elif "take screenshot" in command:
        speak("Taking screenshot")
        pyautogui.screenshot("screenshot.png")
        speak("Screenshot saved")

    # Shutdown
    elif "shutdown" in command:
        speak("Shutting down laptop")
        os.system("shutdown /s /t 5")

    # Restart
    elif "restart" in command:
        speak("Restarting laptop")
        os.system("shutdown /r /t 5")

    # Exit Jarvis
    elif "stop jarvis" in command or "exit" in command:
        speak("Goodbye boss")
        break
        import speech_recognition as sr
import pyttsx3
import datetime
import os
import pywhatkit
import wikipedia
import pyautogui
from AppOpener import open as appopen
import pyjokes

# Voice Engine Setup
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

# Listen Command
def take_command():
    listener = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n🎙 Listening...")
        listener.adjust_for_ambient_noise(source)
        voice = listener.listen(source)

    try:
        command = listener.recognize_google(voice)
        command = command.lower()
        print("👉 You said:", command)
        return command
    except:
        speak("Sorry, I didn't understand.")
        return ""

# Start Jarvis
speak("Hello boss. I am Jarvis full access assistant.")

# MAIN LOOP
while True:
    command = take_command()

    # Exit
    if "stop jarvis" in command or "exit" in command:
        speak("Goodbye boss")
        break

    # Time
    elif "time" in command:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speak("Current time is " + time)

    # Joke
    elif "joke" in command:
        speak(pyjokes.get_joke())

    # Open ANY Website
    elif "open website" in command:
        speak("Tell me website name")
        site = take_command()
        speak("Opening " + site)
        pywhatkit.search(site)

    # Direct Website Commands
    elif "open youtube" in command:
        speak("Opening YouTube")
        os.system("start https://youtube.com")

    elif "open google" in command:
        speak("Opening Google")
        os.system("start https://google.com")

    elif "open instagram" in command:
        speak("Opening Instagram")
        os.system("start https://instagram.com")

    # Play Song or Video
    elif "play" in command:
        song = command.replace("play", "")
        speak("Playing " + song)
        pywhatkit.playonyt(song)

    # Search Anything
    elif "search" in command:
        query = command.replace("search", "")
        speak("Searching " + query)
        pywhatkit.search(query)

    # Wikipedia Info
    elif "who is" in command or "what is" in command:
        speak("Searching Wikipedia")
        result = wikipedia.summary(command, sentences=2)
        speak(result)

    # Open ANY Installed App
    elif "open app" in command:
        speak("Tell me app name")
        app = take_command()
        speak("Opening " + app)
        appopen(app)

    # Screenshot
    elif "take screenshot" in command:
        speak("Taking screenshot")
        pyautogui.screenshot("screenshot.png")
        speak("Screenshot saved")

    # Volume Control
    elif "volume up" in command:
        pyautogui.press("volumeup")
        speak("Volume increased")

    elif "volume down" in command:
        pyautogui.press("volumedown")
        speak("Volume decreased")

    elif "mute" in command:
        pyautogui.press("volumemute")
        speak("Muted")

    # Shutdown / Restart
    elif "shutdown" in command:
        speak("Shutting down system in 5 seconds")
        os.system("shutdown /s /t 5")

    elif "restart" in command:
        speak("Restarting system in 5 seconds")
        os.system("shutdown /r /t 5")

    # Lock Laptop
    elif "lock laptop" in command:
        speak("Locking laptop")
        os.system("rundll32.exe user32.dll,LockWorkStation")

    else:
        speak("Command not added yet boss.")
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