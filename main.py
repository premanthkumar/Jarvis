import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
from brain import ask_ai
from tell_time import t
import pyautogui as pg
import time
import automation as au
# Initialize engine
def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 170)
    voices=engine.getProperty("voices")
    engine.setProperty("voices",voices[1].id)
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()
    engine.stop()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio).lower()
        print("You:", command)
        return command
    except:
        return ""

def process_command(command):
    
    # HARD COMMANDS (system control)
    if "open" in command:
        appname = extract_app_name(command)
        speak(open_any_app(appname))
    elif "time" in command:
        time = datetime.datetime.now().strftime("%H:%M")
        speak(f"The time is {time}")
   
    # AI fallback (brain)
    else:
        response = ask_ai(command)
        speak(response)

def extract_app_name(command):
    command = command.replace("open", "").strip()
    return command

def open_any_app(app_name):
    try:
        webbrowser.open("www."+app_name+".com")
        return f"Opening {app_name}"
    except:
        return "Failed to open app"

# Main loop
speak("Jarvis is online")
speak(t())
pg.moveTo(1729,697)
pg.click()
time.sleep(1)
pg.write(" start index.html",interval= 0.001)
pg.press("enter")
# pg.moveTo(,)
# pg.click()

# pg.moveTo(,)
# pg.click()
while True:
    cmd = listen()
    
    if "search " in cmd:
        au.search(cmd.replace("search ",""))
        continue
    if "scrolldown " in cmd:
        au.scroll()
        continue
    if "close " in cmd:
        au.close()
        continue
    if cmd:
        process_command(cmd)
    if 'exit' in cmd:
        break