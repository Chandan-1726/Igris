
import pyttsx3
import speech_recognition as sr
import time
import os
import random
import datetime
import webbrowser
import sys
import keyboard
from datetime import datetime,timedelta
import threading
import detectMood as dm
import pyjokes
from word2number import w2n
from task_manager import (load_tasks, add_task, check_tasks, show_today_tasks, fix_time, find_file)




admin = "my king"

# Function to make the assistant speak
engine = pyttsx3.init('sapi5')
# voices = engine.getProperty('voices')
# engine.setProperty('voice', voices[1].id)
rate = engine.getProperty('rate')
engine.setProperty('rate', rate-20)

def speak(text):
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()
    time.sleep(0.3)





websites = {
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "gmail": "https://mail.google.com",
    "stackoverflow": "https://stackoverflow.com",
    "github": "https://github.com",
    "chatgpt": "https://chat.openai.com",
    "linkedin": "https://www.linkedin.com",
    "twitter": "https://twitter.com",}

Musics = {
    "favorite music": [],
    "Sad music": ["https://open.spotify.com/track/3hcTFOmxAUSOpZFsmOXEXU",
                   "https://www.youtube.com/watch?v=HhG5j7lD1g8",
                   "https://www.youtube.com/watch?v=RBumgq5yVrA"],
    "relaxing music": ["https://www.youtube.com/watch?v=2OEL4P1Rz04"],
    "focus music": ["https://www.youtube.com/watch?v=WPni755-Krg"],
    "motivational music": ["https://www.youtube.com/watch?v=mgmVOuLgFB0"],
}


shortcuts = {
    "emoji": ["win+."],
    "fullscreen": ["f"],    
    "pause": ["k"],
    "mute": ["m"],
    "copy": ["ctrl+c"],
    "paste": ["ctrl+v"],
    "cut": ["ctrl+x"],
    "close tab": ["ctrl+w"],
    "select": ["shift+>"],
    "reset graphics": ["ctrl+shift+win+b"],
    "run mrt": ["win+r"],
    "clipboard": ["win+v"],
    "shutdown": ["win+x", "u", "u"],
    "screenshot": ["win+shift+t", "enter"],
    "speed increase": ["shift+."],
    "speed decrease": ["shift+,"],
    "close window": ["alt+f4"],
    "minimise window": ["alt+spacebar", "n"],
    "minise all windows": ["win+d"],
    "restore minimised windows": ["win+shift+m"],
    "open task manager": ["ctrl+shift+esc"],
    "find": ["ctrl+f"],
    "find and replace":["ctrl+h"],
    "take a screenshot":["alt+prtscn"],
    "open notification":["win+n"]

}




def google_search(query):
    query = query.replace(" ", "+")   # spaces ko + bana deta hai
    url = f"https://www.google.com/search?q={query}"
    webbrowser.open(url)





def open_with_search(app_name):
    #press win key to start open start menu
    keyboard.press_and_release('win')
    time.sleep(0.3)

    # likho the app name in the search bar
    keyboard.write(app_name)
    time.sleep(0.3) 

    # Press enter to open the app
    keyboard.press_and_release('enter')

    

# Function to take command from the user
def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1.2   # little longer pause before stopping
        r.energy_threshold = 70   # filter background noise(lower value means more sensitive)
        r.dynamic_energy_threshold = False #stops from ignoring small sounds
        r.phrase_threshold = 0.1 #keep it low to detect short commands 
        r.adjust_for_ambient_noise(source, duration=0.1) #calibrate to ambient noise

        audio = r.listen(source)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-IN')  
        print(f"You said: {query}\n")
    except Exception:
        print("Sorry, I didn't catch that.")
        return "None"
    return query.lower()

def notification():
    msg = " ".join(sys.argv[1:])
    return msg

def wish_me():
    hour = datetime.now().hour

    if 0 <= hour < 12:
        return f"Good Morning {admin}."
    if 12 <= hour < 17:
        return f"Good afternoon {admin}."
    else:
        return f"Good evening {admin}."
    

import time

def select(numbers):
    digit = w2n.word_to_num(numbers)
    keyboard.press_and_release('ctrl+shift+3')
    keyboard.press_and_release('space')
    time.sleep(0.1)
    if digit > 1:
        keyboard.press('ctrl')
        time.sleep(0.05)
        for _ in range(digit - 1):
            keyboard.press_and_release('right')
            time.sleep(0.08)   
            keyboard.press_and_release('space')
            time.sleep(0.08)
        keyboard.release('ctrl')

def send(recipient):
    keyboard.press_and_release('ctrl+c')
    time.sleep(0.5)
    
    open_with_search("whatsapp")
    time.sleep(2)
    keyboard.press_and_release('ctrl+f')
    time.sleep(1)
    keyboard.write(recipient)
    time.sleep(1)
    keyboard.press_and_release('enter')
    time.sleep(1)
    keyboard.press_and_release('ctrl+v')
    time.sleep(1)
    keyboard.press_and_release('enter')
    time.sleep(1)
    import pyttsx3
    engine = pyttsx3.init()
    engine.say(f"I have sent the files to {recipient}. anything else sir ?")
    engine.runAndWait()
        


#

# Example usage
def main():
    speak(wish_me())

    show_today_tasks()
    checker = threading.Thread(target=check_tasks, daemon=True)
    checker.start()
    print(load_tasks())

    try:
        result = dm.detect_and_return_mood()
        mood = result['emotion']
        gender = result['gender']
        if mood == "Happy":
            import pyttsx3
            engine = pyttsx3.init()
            engine.say("Sir you seem happy today!")
            engine.runAndWait()
        elif mood == "Angry":
            import pyttsx3
            engine = pyttsx3.init()
            engine.say("Sir, take a deep breath and try to relax.")
            engine.runAndWait()
        elif mood == "Surprise":
            import pyttsx3
            engine = pyttsx3.init()
            engine.say("Wow! You look surprised!")
            engine.runAndWait()
        elif mood == "Neutral":
            pass
        elif mood == "Disgust" or mood == "Sad":
            import pyttsx3
            engine = pyttsx3.init()
            engine.say("Sir, is everything alright? Should I play your favorite music to lighten the mood?")
            engine.runAndWait()
            song_permission = take_command()
            if "yes" in song_permission or "sure" in song_permission or "please" in song_permission or "ok" in song_permission:
                engine.say("Playing your favorite music now.")
                webbrowser.open(random.choice(Musics["Sad music"]))
        elif mood == "Fear":
            import pyttsx3
            engine = pyttsx3.init()
            engine.say("Sir, you don't look good. Is everything okay?")
            engine.runAndWait()
        else:
            pass
        if gender == "Woman":
            import pyttsx3
            engine = pyttsx3.init()
            engine.say("what a beautiful lady just infront of me!")
            engine.runAndWait()
    except:
        import pyttsx3
        engine = pyttsx3.init()
        engine.say("Sir face detection mein kuch problem aa gayi hai.")
        engine.runAndWait()

    while True:
            
            command = take_command()
            

            if "hello" in command:
                import pyttsx3
                engine = pyttsx3.init()
                engine.say(f"How may I be of service {admin}...?")
                engine.runAndWait()

            elif "open" in command:
                app_name = command.split("open")[1].strip()
                import pyttsx3
                engine = pyttsx3.init()
                engine.say(f"As you wish {admin}. Opening " + app_name)
                engine.runAndWait()
                open_with_search(app_name)

            elif "joke" in command:
                joke = pyjokes.get_joke()
                import pyttsx3
                engine = pyttsx3.init()
                engine.say(f"A joke {admin}! Litsen "+ joke)
                engine.runAndWait()
                print(f"Assistant: {joke}")

            elif "find file" in command or "search file" in command:
                speak(f"Sure {admin}. Please tell me the file name.")
                try:
                    filename = input("File name (with extension): ")

                    speak(f"Searching for {filename}")
                    results = find_file(filename)

                    if results:
                        import pyttsx3
                        engine = pyttsx3.init()
                        engine.say(f"I found {len(results)} file(s). Opening the first one.")
                        engine.runAndWait()
                        folder = os.path.dirname(results[0])
                        os.startfile(folder)
                    else:
                        import pyttsx3
                        engine = pyttsx3.init()
                        engine.say("My King, May be you have saved it with a different name.")
                        engine.runAndWait()

                except:
                    speak("Something went wrong while searching the file.")

            elif "select" in command:
                try:
                    fresh = command.replace("file", "files")
                    numbers = fresh.split("select")[1].split("files")[0].replace("to", "two").strip()
                    if "all" in numbers:
                        keyboard.press_and_release("ctrl+a")
                    else:
                        select(numbers)
                except:
                    speak("Sorry, but I couldn't catch the exact prompt")
                time.sleep(5)
                if "send" in command:
                    try:
                        recipient = command.split("to", 1)[1].strip() #in split("to", 1) here the 1 is to select the first to of the sentence
                        
                        send(recipient)
                    except:
                        speak("Sorry, I couldn't send that.")
                elif "delete" in command:
                    keyboard.press_and_release("delete")


            elif "selected" in command:
                try:
                    recipient = command.split("to", 1)[1].strip() 
                    
                    send(recipient)
                except:
                    speak("Sorry, I couldn't send that.")
                    
            
            elif any(site in command for site in websites):
                for site in websites:
                    if site in command:
                        import pyttsx3
                        pyttsx3.speak(f"Opening {site}")
                        webbrowser.open(websites[site])
                        break
            elif "remind" in command:
                try:
                    # Example input:
                    # "remind me on 12 december 5:00 pm to go to apply scholarship"
                    
                    parts = command.split("on") # ["remind me ", " 12 december 5 pm to go to apply scholarship"]
                    datetime_part_and_text = parts[1].strip()     # "12 december 5 pm to go to apply scholarship"
                    task_text = parts[1].split("to")[1].strip()  # "go to apply scholarship"
                    datetime_part = datetime_part_and_text.split("to")[0].strip()  # "12 december 5 pm"

                    date_words = datetime_part.split() # ['12', 'december', '5:00', 'pm']
                    date = date_words[0]
                    month = date_words[1]
                    time1 = date_words[2] + date_words[3]  # "514 p.m."
                    raw_time = time1.replace(".", "")
                    final_time = fix_time(raw_time)

                    full_date = f"{date} {month} {datetime.now().year}"

                    dt = add_task(task_text, full_date, final_time)
                    import pyttsx3
                    pyttsx3.speak(f"Done my King. I will remind you at {dt.strftime('%d %B %I:%M %p')}")
                except:
                    speak("My King, I couldn't save this reminder.")

            
            elif "likho" in command:
                typing_words = command.replace("likho", "").strip()
                try:
                    keyboard.write(typing_words)
                except:
                    import pyttsx3
                    pyttsx3.speak("Sorry, I couldn't type that.")

            elif "click" in command:
                key = command.replace("click", "").strip()
                try:
                    keyboard.press_and_release(key)
                    time.sleep(0.3)
                    import pyttsx3
                    pyttsx3.speak("done sir")
                except:
                    import pyttsx3
                    pyttsx3.speak("Sorry, I couldn't perform the click action.")

            elif "shortcut" in command:
                shortcut_name = command.replace("shortcut", "").strip()
                if shortcut_name in shortcuts:
                    for action in shortcuts[shortcut_name]:

                        try:
                            keyboard.press_and_release(action)
                            time.sleep(0.3)
                        except:
                            import pyttsx3
                            engine = pyttsx3.init()
                            engine.say(f"Sorry {admin}, I couldn't execute the shortcut for {shortcut_name}.")
                            engine.runAndWait()

                    import pyttsx3
                    engine.say(f"Executed the shortcut for {shortcut_name}.")
                    engine.runAndWait()
                else:
                    import pyttsx3
                    pyttsx3.speak(f"Sorry {admin}, I don't have the shortcut for {shortcut_name}.")
                    
            
            elif "stop" in command or "exit" in command:
                import pyttsx3
                pyttsx3.speak(f"Goodbye {admin}!")
                time.sleep(1)
                break
            elif "search" in command:
                question = command.replace("search", "").strip()
                google_search(question)
                import pyttsx3
                pyttsx3.speak(f"searching for {question} in google")
            
# ...existing code...
if __name__ == "__main__":
    main()
# ...existing code...
