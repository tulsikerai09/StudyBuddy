import tkinter as tk
from tkinter import ttk
from task_manager import TaskManager
from notes import NotesOrganizer
from flash_cards import FlashcardApp
from progress import ProgressTracker
from pomodoro import PomodoroTimer
from materials import StudyMaterialStorage
import random


def open_task_manager():
    main_frame.pack_forget()

    # Create a new frame for Task Manager
    task_manager_frame = tk.Frame(root)
    task_manager_frame.pack(fill=tk.BOTH, expand=True)

    # Create a sub-frame for TaskManager to avoid overlapping with Back Button
    task_content_frame = tk.Frame(task_manager_frame)
    task_content_frame.pack(fill=tk.BOTH, expand=True)

    # Load Task Manager inside the sub-frame
    TaskManager(task_content_frame,lambda: go_back(task_manager_frame))
def open_notes():
    main_frame.pack_forget()

    notes_frame = tk.Frame(root)
    notes_frame.pack(fill=tk.BOTH, expand=True)

    notes_content_frame = tk.Frame(notes_frame)
    notes_content_frame.pack(fill=tk.BOTH, expand=True)

    NotesOrganizer(notes_content_frame,lambda: go_back(notes_frame))
def open_flashcards():
    main_frame.pack_forget()

    flashcards_frame = tk.Frame(root)
    flashcards_frame.pack(fill=tk.BOTH, expand=True)

    flashcards_content_frame = tk.Frame(flashcards_frame)
    flashcards_content_frame.pack(fill=tk.BOTH, expand=True)

    FlashcardApp(flashcards_content_frame,lambda: go_back(flashcards_frame))


def open_progress_tracker():
    main_frame.pack_forget()

    progress_tracker_frame = tk.Frame(root)
    progress_tracker_frame.pack(fill=tk.BOTH, expand=True)

    progress_tracker_content_frame = tk.Frame(progress_tracker_frame)
    progress_tracker_content_frame.pack(fill=tk.BOTH, expand=True)

    ProgressTracker(progress_tracker_content_frame,lambda: go_back(progress_tracker_frame))

def open_pomodoro_timer():
    main_frame.pack_forget()

    pomodoro_timer_frame = tk.Frame(root)
    pomodoro_timer_frame.pack(fill=tk.BOTH, expand=True)

    pomodoro_timer_content_frame = tk.Frame(pomodoro_timer_frame)
    pomodoro_timer_content_frame.pack(fill=tk.BOTH, expand=True)

    PomodoroTimer(pomodoro_timer_content_frame,lambda: go_back(pomodoro_timer_frame))

def open_materials():
    main_frame.pack_forget()

    materials_frame = tk.Frame(root)
    materials_frame.pack(fill=tk.BOTH, expand=True)

    materials_content_frame = tk.Frame(materials_frame)
    materials_content_frame.pack(fill=tk.BOTH, expand=True)

    StudyMaterialStorage(materials_content_frame,lambda: go_back(materials_frame))

def go_back(frame):
    frame.pack_forget()
    main_frame.pack(fill=tk.BOTH, expand=True)

# Create main window
root = tk.Tk()
root.title("Personal Study Desk")
root.geometry("600x600")
root.configure(bg='#e0f7fa')

main_frame = tk.Frame(root, bg='#e0f7fa')
main_frame.pack(fill=tk.BOTH, expand=True)

title_label = tk.Label(main_frame, text="Welcome to Personal Study Desk", font=("Arial", 16, "bold"), bg='#e0f7fa')
title_label.pack(pady=20)

desc_label = tk.Label(main_frame, text="Organize your studies efficiently!", font=("Arial", 12), bg='#e0f7fa')
desc_label.pack()

button_frame = tk.Frame(main_frame, bg='#e0f7fa')
button_frame.pack(pady=20)

buttons = [
    ("Task Manager", open_task_manager),
    ("Notes", open_notes),
    ("Pomodoro Timer", open_pomodoro_timer),
    ("Flashcards", open_flashcards),
    ("Store Materials", open_materials),
    ("Progress Tracker", open_progress_tracker),    
]

for text, command in buttons:
    btn = ttk.Button(button_frame, text=text, command=command)
    btn.pack(pady=5, fill='x', padx=20)


# List of daily quotes
QUOTES = [
    "The secret of getting ahead is getting started. - Mark Twain",
    "Don't let what you cannot do interfere with what you can do. - John Wooden",
    "It always seems impossible until it's done. - Nelson Mandela",
    "You don't have to be great to start, but you have to start to be great. - Zig Ziglar",
    "Success is not final, failure is not fatal: It is the courage to continue that counts. - Winston Churchill"
]

def get_daily_quote():
    return random.choice(QUOTES)

# Display quote at startup
quote_label = tk.Label(main_frame, text=get_daily_quote(), font=("Arial", 10, "italic"), wraplength=500, bg='#e0f7fa')
quote_label.pack(pady=10)

root.mainloop()
