import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import json
import os


FILE_NAME = "tasks.json"
tasks = []


# =========================
# COLORS
# =========================

BG_COLOR = "#F7F3FF"
HEADER_COLOR = "#6C5CE7"
CARD_COLOR = "#FFFFFF"
TEXT_COLOR = "#2D3436"

PURPLE = "#6C5CE7"
GREEN = "#00B894"
RED = "#D63031"
BLUE = "#0984E3"
ORANGE = "#E17055"
LIGHT_PURPLE = "#EDE7F6"


# =========================
# LOAD TASKS
# =========================

def load_tasks():
    global tasks

    if os.path.exists(FILE_NAME):

        try:
            with open(FILE_NAME, "r") as file:
                tasks = json.load(file)

            for task in tasks:
                if "last_reminded" not in task:
                    task["last_reminded"] = task.pop("last_reminder", "")

        except:
            tasks = []

    else:
        tasks = []


# =========================
# SAVE TASKS
# =========================

def save_tasks():

    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# =========================
# UPDATE COUNTER
# =========================

def update_counter():

    total = len(tasks)
    completed = sum(
        1 for task in tasks
        if task["completed"]
    )

    counter_label.config(
        text=f"✨ {completed} of {total} tasks completed"
    )


# =========================
# DISPLAY TASKS
# =========================

def display_tasks():

    # Remove old widgets
    for widget in task_frame.winfo_children():
        widget.destroy()

    for index, task in enumerate(tasks):

        create_task_card(index, task)

    update_counter()


# =========================
# CREATE TASK CARD
# =========================

def create_task_card(index, task):

    card = tk.Frame(
        task_frame,
        bg=CARD_COLOR,
        highlightbackground="#E0D7F5",
        highlightthickness=1
    )

    card.pack(
        fill="x",
        padx=15,
        pady=6
    )

    # Task text
    if task["completed"]:

        title_color = "#95A5A6"
        symbol = "✓"

    else:

        title_color = TEXT_COLOR
        symbol = "○"

    title_label = tk.Label(
        card,
        text=f"{symbol}  {task['title']}",
        font=("Segoe UI", 12, "bold"),
        bg=CARD_COLOR,
        fg=title_color,
        anchor="w"
    )

    title_label.pack(
        side="left",
        padx=15,
        pady=12
    )

    # Reminder time
    if task["time"]:

        reminder_label = tk.Label(
            card,
            text=f"⏰ {task['time']}",
            font=("Segoe UI", 10),
            bg="#FFF3E0",
            fg=ORANGE
        )

        reminder_label.pack(
            side="left",
            padx=5
        )

    # Complete button
    complete_button = tk.Button(
        card,
        text="✓",
        font=("Segoe UI", 11, "bold"),
        bg=GREEN,
        fg="white",
        activebackground="#019875",
        activeforeground="white",
        relief="flat",
        width=3,
        cursor="hand2",
        command=lambda i=index: complete_task(i)
    )

    complete_button.pack(
        side="right",
        padx=5,
        pady=7
    )

    # Delete button
    delete_button = tk.Button(
        card,
        text="🗑",
        font=("Segoe UI", 10),
        bg=RED,
        fg="white",
        activebackground="#B71C1C",
        activeforeground="white",
        relief="flat",
        width=3,
        cursor="hand2",
        command=lambda i=index: delete_task(i)
    )

    delete_button.pack(
        side="right",
        padx=5,
        pady=7
    )


# =========================
# ADD TASK
# =========================

def add_task():

    title = task_entry.get().strip()
    reminder_time = time_entry.get().strip()

    if title == "":

        messagebox.showwarning(
            "Missing Task",
            "Please enter a task."
        )

        return

    # Validate time
    if reminder_time:

        try:

            datetime.strptime(
                reminder_time,
                "%H:%M"
            )

        except ValueError:

            messagebox.showwarning(
                "Invalid Time",
                "Please use HH:MM format.\nExample: 18:30"
            )

            return

    new_task = {

        "title": title,

        "time": reminder_time,

        "completed": False,

        "last_reminded": ""

    }

    tasks.append(new_task)

    save_tasks()

    display_tasks()

    task_entry.delete(0, tk.END)

    time_entry.delete(0, tk.END)


# =========================
# COMPLETE TASK
# =========================

def complete_task(index):

    tasks[index]["completed"] = not tasks[index]["completed"]

    save_tasks()

    display_tasks()


# =========================
# DELETE TASK
# =========================

def delete_task(index):

    task_name = tasks[index]["title"]

    answer = messagebox.askyesno(
        "Delete Task",
        f"Do you want to delete:\n\n{task_name}?"
    )

    if answer:

        tasks.pop(index)

        save_tasks()

        display_tasks()


# =========================
# DEFAULT DAILY TASKS
# =========================

def add_default_tasks():

    if len(tasks) > 0:

        messagebox.showinfo(
            "Daily Challenge",
            "You already have tasks."
        )

        return

    default_tasks = [

        "Wake up at 6:30 AM",

        "Drink 1 glass of hot water",

        "Exercise",

        "Meditate 10 minutes",

        "Healthy meals",

        "Study Routine",

        "Plan next day in advance",

        "Check notifications",

        "Sleep",

        "Sleep before 11:30 PM"

    ]

    for task in default_tasks:

        tasks.append({

            "title": task,

            "time": "",

            "completed": False,

            "last_reminded": ""

        })

    save_tasks()

    display_tasks()


# =========================
# CHECK REMINDERS
# =========================

def check_reminders():

    now = datetime.now()

    current_time = now.strftime("%H:%M")

    today = now.strftime("%Y-%m-%d")

    for task in tasks:

        if (
            task["time"] == current_time
            and not task["completed"]
            and task["last_reminded"] != today
        ):

            messagebox.showinfo(
                "⏰ Reminder",
                f"Time for:\n\n{task['title']}"
            )

            task["last_reminded"] = today

            save_tasks()

    root.after(
        30000,
        check_reminders
    )


# =========================
# MAIN WINDOW
# =========================

load_tasks()

root = tk.Tk()

root.title(
    "🌸 My Daily To-Do & Reminder"
)

root.geometry(
    "720x700"
)

root.resizable(
    False,
    False
)

root.configure(
    bg=BG_COLOR
)


# =========================
# HEADER
# =========================

header = tk.Frame(
    root,
    bg=HEADER_COLOR,
    height=120
)

header.pack(
    fill="x"
)

header.pack_propagate(False)


title_label = tk.Label(
    header,
    text="🌸 My Daily Planner",
    font=("Segoe UI", 25, "bold"),
    bg=HEADER_COLOR,
    fg="white"
)

title_label.pack(
    pady=(18, 0)
)


subtitle_label = tk.Label(
    header,
    text="Plan • Focus • Complete • Repeat ✨",
    font=("Segoe UI", 11),
    bg=HEADER_COLOR,
    fg="#EDE7F6"
)

subtitle_label.pack(
    pady=5
)


# =========================
# INPUT SECTION
# =========================

input_card = tk.Frame(
    root,
    bg=CARD_COLOR
)

input_card.pack(
    fill="x",
    padx=25,
    pady=18
)


# Task label
tk.Label(
    input_card,
    text="📝 Add a new task",
    font=("Segoe UI", 13, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR
).pack(
    anchor="w",
    padx=20,
    pady=(15, 5)
)


# Task entry
task_entry = tk.Entry(
    input_card,
    font=("Segoe UI", 12),
    bg="#F8F7FC",
    fg=TEXT_COLOR,
    relief="flat",
    highlightthickness=1,
    highlightbackground="#DDD6FE",
    highlightcolor=PURPLE
)

task_entry.pack(
    fill="x",
    padx=20,
    ipady=8
)


# Time section
time_frame = tk.Frame(
    input_card,
    bg=CARD_COLOR
)

time_frame.pack(
    fill="x",
    padx=20,
    pady=12
)


tk.Label(
    time_frame,
    text="⏰ Reminder Time:",
    font=("Segoe UI", 10, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR
).pack(
    side="left"
)


time_entry = tk.Entry(
    time_frame,
    width=12,
    font=("Segoe UI", 11),
    bg="#F8F7FC",
    relief="flat",
    highlightthickness=1,
    highlightbackground="#DDD6FE"
)

time_entry.pack(
    side="left",
    padx=10,
    ipady=5
)


tk.Label(
    time_frame,
    text="Example: 18:30",
    font=("Segoe UI", 9),
    bg=CARD_COLOR,
    fg="#888888"
).pack(
    side="left"
)


# Add button
add_button = tk.Button(
    input_card,
    text="➕  Add Task",
    font=("Segoe UI", 11, "bold"),
    bg=PURPLE,
    fg="white",
    activebackground="#5849C4",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    command=add_task
)

add_button.pack(
    pady=(0, 18),
    ipadx=20,
    ipady=5
)


# =========================
# COUNTER
# =========================

counter_label = tk.Label(
    root,
    text="✨ 0 of 0 tasks completed",
    font=("Segoe UI", 12, "bold"),
    bg=BG_COLOR,
    fg=PURPLE
)

counter_label.pack(
    pady=(0, 8)
)


# =========================
# TASK LIST
# =========================

list_container = tk.Frame(
    root,
    bg=BG_COLOR
)

list_container.pack(
    fill="both",
    expand=True
)


# Canvas for scrolling
canvas = tk.Canvas(
    list_container,
    bg=BG_COLOR,
    highlightthickness=0
)

scrollbar = tk.Scrollbar(
    list_container,
    orient="vertical",
    command=canvas.yview
)

task_frame = tk.Frame(
    canvas,
    bg=BG_COLOR
)


task_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(
        scrollregion=canvas.bbox("all")
    )
)


canvas.create_window(
    (0, 0),
    window=task_frame,
    anchor="nw",
    width=670
)


canvas.configure(
    yscrollcommand=scrollbar.set
)


canvas.pack(
    side="left",
    fill="both",
    expand=True
)

scrollbar.pack(
    side="right",
    fill="y"
)


# =========================
# DAILY CHALLENGE BUTTON
# =========================

daily_button = tk.Button(
    root,
    text="🌷  Add Daily Challenge Tasks",
    font=("Segoe UI", 11, "bold"),
    bg=ORANGE,
    fg="white",
    activebackground="#C75B43",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    command=add_default_tasks
)

daily_button.pack(
    pady=15,
    ipadx=15,
    ipady=7
)


# =========================
# START APP
# =========================

display_tasks()

check_reminders()

root.mainloop()