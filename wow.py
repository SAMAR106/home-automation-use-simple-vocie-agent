import cv2
from ultralytics import YOLO
import speech_recognition as sr
import pyttsx3
import threading

# -------------------------------
# Jarvis Voice Engine
# -------------------------------
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# -------------------------------
# Voice Command Listener
# -------------------------------
command = ""

def listen_command():
    global command
    recognizer = sr.Recognizer()

    while True:
        with sr.Microphone() as source:
            print("🎤 Listening Jarvis...")
            audio = recognizer.listen(source)

        try:
            text = recognizer.recognize_google(audio).lower()
            print("You said:", text)

            command = text

        except:
            continue

# -------------------------------
# Start Listener Thread
# -------------------------------
threading.Thread(target=listen_command, daemon=True).start()

# -------------------------------
# Load YOLO Model
# -------------------------------
model = YOLO("yolov5s.pt")

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print(" Camera accessible")
    exit()

# -------------------------------
# Fullscreen Window Setup
# -------------------------------
window_name = "YOLOv5 Object Detection"
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
cv2.setWindowProperty(
    window_name,
    cv2.WND_PROP_FULLSCREEN,
    cv2.WINDOW_FULLSCREEN
)

# -------------------------------
# Jarvis Control Variables
# -------------------------------
detection_active = False
speak("Jarvis ready boss. Say start detection.")

# -------------------------------
# Main Loop
# -------------------------------
while True:
    ret, frame = cap.read()
    if not ret:
        break

    # ---------------------------
    # Voice Commands
    # ---------------------------
    if "start " in command:
        detection_active = True
        speak("Starting object detection boss")
        command = ""

    elif "stop " in command:
        detection_active = False
        speak("Detection stopped boss")
        command = ""

    elif "exit" in command or "quit" in command:
        speak("Goodbye boss")
        break

    # ---------------------------
    # YOLO Detection Only if Active
    # ---------------------------
    if detection_active:
        results = model(frame, conf=0.5)
        annotated_frame = results[0].plot()
    else:
        annotated_frame = frame

    # Show Output
    cv2.imshow(window_name, annotated_frame)

    # Manual Quit Key
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()











