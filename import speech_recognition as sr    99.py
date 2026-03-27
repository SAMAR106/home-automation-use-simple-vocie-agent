import speech_recognition as sr
import datetime
import os
import webbrowser
import pywhatkit
import wikipedia
import pyautogui
from gtts import gTTS
import pygame
import time
import uuid

# =====================================
# ✅ SPEAK FUNCTION (NO MP3 ERROR)
# =====================================
def speak(text):
    print("Jarvis:", text)

    filename = f"jarvis_{uuid.uuid4()}.mp3"

    tts = gTTS(text=text, lang="en")
    tts.save(filename)

    pygame.mixer.init()
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        time.sleep(0.2)

    pygame.mixer.music.stop()
    pygame.mixer.quit()

    os.remove(filename)


# =====================================
# ✅ LISTEN FUNCTION
# =====================================
def take_command():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("\n🎙 Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)


# ✅ START JARVIS
# =====================================
speak("Hello boss. I am Jarvis AI assistant how can help u . Ready for voice commands.")


# =====================================
# ✅ MAIN LOOP
# =====================================
while True:

    command = take_command()

    # ---------------- EXIT ----------------
    if "stop jarvis" in command or "exit" in command:
        speak("thank you boss agent off")
        break

    # ---------------- TIME ----------------
    elif "time" in command:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak("Current time is " + now)

    # ---------------- DATE ----------------
    elif "date" in command:
        today = datetime.datetime.now().strftime("%d %B %Y")
        speak("Today's date is " + today)

    # ---------------- WEBSITES ----------------
    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "open instagram" in command:
        speak("Opening Instagram")
        webbrowser.open("https://instagram.com")

    elif "open chatgpt" in command:
        speak("Opening ChatGPT")
        webbrowser.open("https://chat.openai.com")

    # ---------------- SEARCH ----------------
    elif "search" in command:
        query = command.replace("search", "")
        speak("Searching " + query)
        pywhatkit.search(query)

    # ---------------- PLAY SONG ----------------
    elif "play" in command:
        song = command.replace("play", "")
        speak("Playing " + song)
        pywhatkit.playonyt(song)

    # ---------------- WIKIPEDIA AI ----------------
    elif "who is" in command or "what is" in command:
        speak("Checking Wikipedia")
        result = wikipedia.summary(command, sentences=2)
        speak(result)

    # ---------------- OPEN APPS ----------------
    elif "open chrome" in command:
        speak("Opening Chrome")
        os.system("start chrome")

    elif "open notepad" in command:
        speak("Opening Notepad")
        os.system("start notepad")

    elif "open calculator" in command:
        speak("Opening Calculator")
        os.system("start calc")

    elif "open telegram" in command:
        speak("Opening Telegram")
        os.startfile(r"https://web.telegram.org/k/")

    elif "open whatsapp" in command:
        speak("Opening whatsapp")
        os.startfile(r"https://web.whatsapp.com/")

    elif "open vscode" in command:
        speak("Opening Visual Studio Code")
        os.system("code")

    # ---------------- VOLUME CONTROL ----------------
    elif "volume up" in command:
        pyautogui.press("volumeup")
        speak("Volume increased")

    elif "volume down" in command:
        pyautogui.press("volumedown")
        speak("Volume decreased")

    elif "mute" in command:
        pyautogui.press("volumemute")
        speak("Muted")

    # ---------------- SCREENSHOT ----------------
    elif "take screenshot" in command:
        speak("Taking screenshot")
        pyautogui.screenshot("screenshot.png")
        speak("Screenshot saved")

    # ---------------- SHUTDOWN ----------------
    elif "shutdown" in command:
        speak("Shutting down in 5 seconds")
        os.system("shutdown /s /t 5")

    # ---------------- RESTART ----------------
    elif "restart" in command:
        speak("Restarting in 5 seconds")
        os.system("shutdown /r /t 5")

    # ---------------- UNKNOWN ----------------
  