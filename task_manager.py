import os
import json
import time
from datetime import datetime, timedelta

# Load saved tasks from file
TASK_FILE = "tasks.json"
def load_tasks():
    if not os.path.exists(TASK_FILE):
        return []
    with open(TASK_FILE, "r") as f:
        return json.load(f)

# Save tasks to file
def save_tasks(tasks):
    with open(TASK_FILE, "w") as f:
        json.dump(tasks, f)

# Add a new reminder task
def add_task(text, date_str, time_str):
    tasks = load_tasks()
    dt = datetime.strptime(date_str + " " + time_str, "%d %B %Y %I:%M %p")
    tasks.append({"task": text, "time": dt.strftime("%Y-%m-%d %H:%M")})
    save_tasks(tasks)
    return dt


def check_tasks():
    while True:
        tasks = load_tasks()
        now = datetime.now()

        for t in tasks[:]:
            task_time = datetime.strptime(t["time"], "%Y-%m-%d %H:%M")
            diff = task_time - now

            # 10 min left
            if timedelta(minutes=9) < diff <= timedelta(minutes=10):
                import pyttsx3
                engine = pyttsx3.init()
                engine.say(f"My King, 10 minutes left for: {t['task']}")
                engine.runAndWait()

            # Time is up
            if diff <= timedelta(seconds=0):
                import pyttsx3
                engine = pyttsx3.init()
                engine.say(f"My King, now it's time to: {t['task']}")
                engine.runAndWait()
                tasks.remove(t)
                save_tasks(tasks)

        time.sleep(60)   # check every 10 minute

def show_today_tasks():
    tasks = load_tasks()
    today = datetime.now().date()

    todays = []
    for t in tasks:
        tdt = datetime.strptime(t["time"], "%Y-%m-%d %H:%M")
        if tdt.date() == today:
            todays.append(f"{t['task']} at {tdt.strftime('%I:%M %p')}")

    if todays:
        import pyttsx3
        engine = pyttsx3.init()

        engine.say("My King, here are your tasks for today:")
        engine.runAndWait()
        for x in todays:
            import pyttsx3
            engine = pyttsx3.init()
            engine.say(x)
            engine.runAndWait()

def fix_time(raw):
    raw = raw.lower().replace(".", "").replace(" ", "")
    # example inputs: "437pm", "39pm", "5:14pm"

    # Extract am/pm
    mer = "pm" if "pm" in raw else "am"
    raw = raw.replace("pm", "").replace("am", "")

    # If raw contains colon already: "5:14"
    if ":" in raw:
        return raw + " " + mer

    # Otherwise it's smashed like "437"
    if len(raw) >= 3:
        hour = raw[:-2]
        minute = raw[-2:]
        return f"{hour}:{minute} {mer}"

    # If length is 2 → assume hour + minute
    if len(raw) == 2:
        hour = raw[0]
        minute = raw[1] + "0"
        return f"{hour}:{minute} {mer}"

    # If length is 1 → assume only hour
    if len(raw) == 1:
        return f"{raw}:00 {mer}"

    return None

def find_file(filename, search_path="C:/"):
    matches = []

    for root, dirs, files in os.walk(search_path):
        for file in files:
            if filename.lower() in file.lower():
                full_path = os.path.join(root, file)
                matches.append(full_path)

        # limit results to avoid hanging system
        if len(matches) >= 5:
            break

    return matches
