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
import librosa
import numpy as np
import soundfile as sf
import speech_recognition as sr
import librosa
import numpy as np
import soundfile as sf
import time
import os

# ===============================
# FILE PATHS
# ===============================
BOSS_VOICE = "boss.wav"
TEST_VOICE = "test.wav"

# ===============================
# RECORD VOICE FUNCTION
# ===============================
def record_voice(filename, duration=5):
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print(f"🎙 Recording {filename} for {duration} seconds...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source, timeout=duration, phrase_time_limit=duration)

    with open(filename, "wb") as f:
        f.write(audio.get_wav_data())

    print("✅ Recording saved")

# ===============================
# FEATURE EXTRACTION
# ===============================
def extract_features(file):
    y, sr_rate = librosa.load(file, sr=None)
    mfcc = librosa.feature.mfcc(y=y, sr=sr_rate, n_mfcc=20)
    return np.mean(mfcc.T, axis=0)

# ===============================
# VOICE COMPARISON
# ===============================
def compare_voices(file1, file2):
    f1 = extract_features(file1)
    f2 = extract_features(file2)

    similarity = np.dot(f1, f2) / (np.linalg.norm(f1) * np.linalg.norm(f2))
    return similarity

# ===============================
# REGISTER BOSS VOICE (RUN ONCE)
# ===============================
def register_boss():
    print("🔐 Boss registration started")
    record_voice(BOSS_VOICE)
    print("🎉 Boss voice registered successfully")

# ===============================
# VERIFY BOSS VOICE (LIVE)
# ===============================
def verify_boss():
    print("🛂 Speak for verification")
    record_voice(TEST_VOICE)

    score = compare_voices(BOSS_VOICE, TEST_VOICE)
    print(f"🔍 Voice similarity score: {score:.2f}")

    if score > 0.80:   # threshold
        print("✅ Boss verified")
        return True
    else:
        print("❌ Voice not recognized")
        return False

# ===============================
# JARVIS MAIN LOGIC
# ===============================
if __name__ == "__main__":

    if not os.path.exists(BOSS_VOICE):
        register_boss()

    print("\nJarvis: Say your voice key")
    if verify_boss():
        print("Jarvis: Welcome back boss 🔥")
        # ENABLE JARVIS COMMANDS HERE
    else:
        print("Jarvis: Access denied ❌")


# =====================================
# ✅ SPEAK FUNCTION
# =====================================
def speak(text):
    print("jarvis:", text)

    filename = f"jarvis_{uuid.uuid4()}.mp3"
    tts = gTTS(text=text, lang="en")
    tts.save(filename)

    pygame.mixer.init()
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        time.sleep(0.2)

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

    try:
        command = r.recognize_google(audio)
        command = command.lower()
        print("You:", command)
        return command
    except:
        speak("Sorry boss, please say again.")
        return ""


# =====================================
# ✅ VOICE PASSWORD ACTIVATION
# =====================================
def activate_jarvis():
    speak("Say your secret voice key")

    command = take_command()

    if "agent on" in command:
        speak("Welcome back boss. Jarvis activated.")
        return True
    else:
        speak("Access denied.")
        return False


# =====================================
# ✅ START PROGRAM
# =====================================
speak("Hello boss. I am Jarvis AI assistant.")

if activate_jarvis():

    while True:

        command = take_command()

        # ---------------- EXIT ----------------
        if "agent of" in command or "exit" in command:
            speak("Thank you boss. Jarvis signing off.")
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

        # ---------------- WIKIPEDIA ----------------
        elif "who is" in command or "what is" in command:
            try:
                speak("Checking Wikipedia")
                result = wikipedia.summary(command, sentences=2)
                speak(result)
            except:
                speak("Sorry boss, I couldn't find the answer.")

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
            webbrowser.open("https://web.telegram.org")

        elif "open whatsapp" in command:
            speak("Opening WhatsApp")
            webbrowser.open("https://web.whatsapp.com")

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

        elif "restart" in command:
            speak("Restarting in 5 seconds")
            os.system("shutdown /r /t 5")

        elif "lock the screen" in command or "lock" in command:
            speak("Locking the screen")
            os.system("rundll32.exe user32.dll,LockWorkStation")

        # ---------------- UNKNOWN ----------------
        else:
            speak("Jarvis waiting for your command.")
