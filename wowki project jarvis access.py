import requests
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
# 🔑 BLYNK DETAILS
# =====================================
BLYNK_TOKEN = "0EHhayeGv0JLPHE98baO832SLzR52z3_" 
def blynk_control(vpin, value):
    url = f"https://blynk.cloud/external/api/update?token={BLYNK_TOKEN}&{vpin}={value}"
    requests.get(url)


# =====================================
# 🔊 SPEAK FUNCTION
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

    pygame.mixer.quit()
    os.remove(filename)


# =====================================
# 🎙 ALWAYS LISTEN (SILENT)
# =====================================
def take_command():
    r = sr.Recognizer()
    r.energy_threshold = 300
    r.dynamic_energy_threshold = True

    with sr.Microphone() as source:
        try:
            audio = r.listen(source)
            command = r.recognize_google(audio).lower()
            print("You:", command)
            return command
        except:
            return ""
        
        
    # 📚 WIKIPEDIA SEARCH (DEFINE FIRST!)
# =====================================
def wikipedia_search(query):
    try:
        return wikipedia.summary(query, sentences=3)

    except wikipedia.DisambiguationError as e:
        best = resolve_ambiguity(query, e.options)
        return wikipedia.summary(best, sentences=3)

    except wikipedia.PageError:
        return "Sorry, I couldn't find information on that."
    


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

         

        # ---------------- ALL APPS / WEBSITES ----------------
        elif "open gmail" in command:
            speak("Opening Gmail")
            webbrowser.open("https://mail.google.com")

        elif "open facebook" in command:
            speak("Opening Facebook")
            webbrowser.open("https://facebook.com")

        elif "open twitter" in command or "open x" in command:
            speak("Opening Twitter")
            webbrowser.open("https://x.com")

        elif "open linkedin" in command:
            speak("Opening LinkedIn")
            webbrowser.open("https://linkedin.com")

        elif "open github" in command:
            speak("Opening GitHub")
            webbrowser.open("https://github.com")

        elif "open stackoverflow" in command:
            speak("Opening Stack Overflow")
            webbrowser.open("https://stackoverflow.com")

        elif "open amazon" in command:
            speak("Opening Amazon")
            webbrowser.open("https://amazon.in")

        elif "open flipkart" in command:
            speak("Opening Flipkart")
            webbrowser.open("https://flipkart.com")

        elif "open netflix" in command:
            speak("Opening Netflix")
            webbrowser.open("https://netflix.com")

        elif "open spotify" in command:
            speak("Opening Spotify")
            webbrowser.open("https://open.spotify.com")

        elif "open google map" in command:
            speak("Opening Google Maps")
            webbrowser.open("https://maps.google.com")

        elif "open drive" in command or "open google drive" in command:
            speak("Opening Google Drive")
            webbrowser.open("https://drive.google.com")


        # LIGHT (V1)
        elif "light on" in command:
            speak("Light turned on")
            blynk_control("V1", 1)

        elif "light off" in command:
            speak("Light turned off")
            blynk_control("V1", 0)

        # FAN (V2)
        elif "fan on" in command:
            speak("Fan turned on")
            blynk_control("V2", 1)

        elif "fan off" in command:
            speak("Fan turned off")
            blynk_control("V2", 0)

        # AC (V3)
        elif "ac on" in command or "plug on" in command:
            speak("Ac turned on")
            blynk_control("V3", 1)

        elif "ac off" in command or "plug off" in command:
            speak("Ac turned off")
            blynk_control("V3", 0)  
        

         #  (V4)
        elif "heater on" in command or "plug on" in command:
            speak("Heater turned on")
            blynk_control("V4", 1)

        elif "heater off" in command or "plug off" in command:
            speak("heater turned off")
            blynk_control("V4", 0)  
        



        # ALL DEVICES
        elif "all lights on" in command:
            speak("All devices turned on")
            blynk_control("V1", 1)
            blynk_control("V2", 1)
            blynk_control("V3", 1)
            blynk_control("V4", 1)

        elif "all lights off" in command:
            speak("All devices turned off")
            blynk_control("V1", 0)
            blynk_control("V2", 0)
            blynk_control("V3", 0)
            blynk_control("V4", 0)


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

        elif "open gpt" in command:
            speak("Opening ChatGPT")
            webbrowser.open("https://chat.openai.com")

        # ---------------- SEARCH ----------------


        elif "search" in command:
            query = command.replace("search", "")
            speak("Searching " + query)
            pywhatkit.search(query)

        # ---------------- PLAY SONG ----------------
       


# ---------------- PLAY SONG ----------------
        elif command.startswith("play"):
            song = command.replace("play", "").strip()

            if song == "":
                play_pause()

            # 🎧 Spotify priority
            elif "spotify" in song:
                song = song.replace("spotify", "").strip()
                speak(f"Playing {song}  Spotify")

                song_url = f"https://open.spotify.com/search/{song.replace(' ', '%20')}"
                webbrowser.open(song_url)

        
               
      # ▶️ YouTube forced
            elif "youtube" in song:
                song = song.replace("youtube", "").strip()
                speak(f"Playing {song}  YouTube")
                pywhatkit.playonyt(song)

            # 🧠 AUTO MODE (Spotify → YouTube fallback)
            else:
                try:
                    speak(f"Playing {song} on Spotify")
                    song_url = f"https://open.spotify.com/search/{song.replace(' ', '%20')}"
                    webbrowser.open(song_url)
                   
                   
                    

                except:
                    speak("Spotify failed, playing on YouTube")
                    pywhatkit.playonyt(song)



        # ---------------- WIKIPEDIA ----------------
        elif "who is" in command or "what is" in command or "who was" in command or "who are" in command or "tell me" in command:
            speak("Nice question! Let me check.")
            result = wikipedia_search(command)
            if result:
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
            webbrowser.open("https://web.telegram.org")

        elif "open whatsapp" in command:
            speak("Opening WhatsApp")
            webbrowser.open("https://web.whatsapp.com")

        elif "open vs code" in command:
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

        elif "close tab" in command or "closing tabs" in command:
           speak("Closing Microsoft Edge boss")
           os.system("taskkill /f /im msedge.exe")

           

 # ---------------- AI FALLBACK (GROQ) ----------------
    else:
            speak(ask_groq(command))
def resolve_ambiguity(query, options):
    query = query.lower()

    # Context clues
    if "program" in query or "code" in query or "language" in query:
        for opt in options:
            if "programming language" in opt.lower():
                return opt

    # Default fallback
    for opt in options:
        if "programming language" in opt.lower():
            return opt

    # Last resort
    return options[0]
def ask_user_choice(options, max_options=3):
    speak("I found multiple meanings. Please choose one.")

    for i, option in enumerate(options[:max_options], start=1):
        speak(f"Option {i}: {option}")

    speak("Say the option number.")

    choice = take_command().lower()

    for num in ["one", "two", "three", "1", "2", "3"]:
        if num in choice:
            return options[int(num.replace("one","1").replace("two","2").replace("three","3")) - 1]

    speak("I will choose the most common meaning.")
    return options[0]


