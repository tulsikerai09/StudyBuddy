import tkinter as tk
import sqlite3
from tkinter import messagebox
import time
import threading
import winsound  # For Windows sound notifications (use playsound for other OS)

# Pomodoro Timer Class
class PomodoroTimer:
    def __init__(self, parent, go_back_callback=None):
        self.parent = parent
        self.go_back_callback = go_back_callback
        self.conn = sqlite3.connect("study_desk.db")
        self.cursor = self.conn.cursor()
        
        # Timer Variables
        self.work_time = (1) * 60  # Default 25 minutes
        self.break_time = 5 * 60   # Default 5 minutes
        self.time_left = self.work_time
        self.is_running = False
        self.is_work_session = True

        for widget in self.parent.winfo_children():
            widget.destroy()
        
        self.label = tk.Label(parent, text="Pomodoro Timer", font=("Arial", 14))
        self.label.pack()

        self.time_display = tk.Label(parent, text=self.format_time(self.time_left), font=("Arial", 24))
        self.time_display.pack()

        self.start_button = tk.Button(parent, text="Start", command=self.start_timer)
        self.start_button.pack()

        self.pause_button = tk.Button(parent, text="Pause", command=self.pause_timer)
        self.pause_button.pack()

        self.reset_button = tk.Button(parent, text="Reset", command=self.reset_timer)
        self.reset_button.pack()

        if self.go_back_callback:
            self.back_button = tk.Button(parent, text="Back", command=self.go_back_callback)
            self.back_button.pack(pady=10)

    def format_time(self, seconds):
        mins, secs = divmod(seconds, 60)
        return f"{mins:02}:{secs:02}"

    def start_timer(self):
        if not self.is_running:
            self.is_running = True
            threading.Thread(target=self.run_timer, daemon=True).start()

    def run_timer(self):
        while self.is_running and self.time_left > 0:
            time.sleep(1)
            self.time_left -= 1
            self.time_display.config(text=self.format_time(self.time_left))

        if self.time_left == 0:
            self.notify()

    def pause_timer(self):
        self.is_running = False

    def reset_timer(self):
        self.is_running = False
        self.time_left = self.work_time if self.is_work_session else self.break_time
        self.time_display.config(text=self.format_time(self.time_left))

    def notify(self):
        if self.is_work_session:
            messagebox.showinfo("Break Time!", "Take a 5-minute break!")
            self.time_left = self.break_time
            self.is_work_session = False
        else:
            messagebox.showinfo("Work Time!", "Start another 25-minute session!")
            self.time_left = self.work_time
            self.is_work_session = True

        # Play a sound (for Windows)
        winsound.Beep(1000, 500)

        self.is_running = False
        self.time_display.config(text=self.format_time(self.time_left))
        self.start_timer()
    
    

if __name__ == "__main__":
    root = tk.Tk()
    app = PomodoroTimer(root)
    root.mainloop()