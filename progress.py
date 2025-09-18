import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt

class ProgressTracker:
    def __init__(self, parent, go_back_callback=None):
        self.parent = parent
        self.go_back_callback = go_back_callback
        self.conn = sqlite3.connect("study_desk.db")
        self.cursor = self.conn.cursor()

        # Create table if not exists
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS progress (
                     id INTEGER PRIMARY KEY,
                     task TEXT,
                     status TEXT)''')
        self.conn.commit()

        # UI Components
        for widget in self.parent.winfo_children():
            widget.destroy()

        self.task_label = tk.Label(parent, text="Task:")
        self.task_label.pack()
        self.task_entry = tk.Entry(parent)
        self.task_entry.pack(fill=tk.X)

        self.status_label = tk.Label(parent, text="Status:")
        self.status_label.pack()
        self.status_var = tk.StringVar(value="Pending")
        self.status_dropdown = ttk.Combobox(parent, textvariable=self.status_var, values=["Pending", "In Progress", "Completed"])
        self.status_dropdown.pack()

        self.add_button = tk.Button(parent, text="Add Task", command=self.add_task)
        self.add_button.pack()

        self.task_list = tk.Listbox(parent)
        self.task_list.pack(fill=tk.BOTH, expand=True)
        self.task_list.bind("<Double-Button-1>", self.toggle_status)

        self.progress_label = tk.Label(parent, text="Progress: 0%")
        self.progress_label.pack()

        self.progress_bar = ttk.Progressbar(parent, length=400, mode="determinate")
        self.progress_bar.pack()

        self.show_graph_button = tk.Button(parent, text="Show Progress Graph", command=self.show_graph)
        self.show_graph_button.pack()

        self.delete_button = tk.Button(parent, text="Delete Task", command=self.delete_task)
        self.delete_button.pack()

        self.load_tasks()
        if self.go_back_callback:
            self.back_button = tk.Button(parent, text="Back", command=self.go_back_callback)
            self.back_button.pack(pady=10)

        self.parent.bind("<Destroy>", self.on_close)

    def add_task(self):
        task = self.task_entry.get()
        status = self.status_var.get()

        if not task:
            messagebox.showwarning("Warning", "Task cannot be empty!")
            return

        self.cursor.execute("INSERT INTO progress (task, status) VALUES (?, ?)", (task, status))
        self.conn.commit()
        self.load_tasks()
        self.task_entry.delete(0, tk.END)

    def load_tasks(self):
        self.task_list.delete(0, tk.END)
        self.cursor.execute("SELECT * FROM progress")
        tasks = self.cursor.fetchall()
        for task in tasks:
            self.task_list.insert(tk.END, f"{task[1]} [{task[2]}]")
        self.update_progress()


    def complete_task(self):
        selected = self.task_list.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Select a task first!")
            return

        task_text = self.task_list.get(selected)
        title = task_text.split(" - ")[0]

        self.cursor.execute("UPDATE progress SET status='Completed' WHERE title=?", (title,))
        self.conn.commit()
        self.load_tasks()

    def toggle_status(self, event):
        selected = self.task_list.curselection()
        if not selected:
            return

        task_text = self.task_list.get(selected)
        task_name = task_text.split(" [")[0]

        self.cursor.execute("SELECT * FROM progress WHERE task=?", (task_name,))
        self.task = self.cursor.fetchone()
        
        if self.task[2] == "Pending":
            new_status = "In Progress"
        elif self.task[2] == "In Progress":
            new_status = "Completed"
        else:
            new_status = "Pending"

        self.cursor.execute("UPDATE progress SET status=? WHERE id=?", (new_status, self.task[0]))
        self.conn.commit()
        self.load_tasks()


    def delete_task(self):
        selected = self.task_list.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Select a task to delete!")
            return

        task_text = self.task_list.get(selected)
        task_name = task_text.split(" [")[0]

        self.cursor.execute("DELETE FROM progress WHERE task=?", (task_name,))
        self.conn.commit()
        self.load_tasks()

    def update_progress(self):
        self.cursor.execute("SELECT COUNT(*) FROM progress")
        total_tasks = self.cursor.fetchone()[0]

        self.cursor.execute("SELECT COUNT(*) FROM progress WHERE status='Completed'")
        completed_tasks = self.cursor.fetchone()[0]

        progress = int((completed_tasks / total_tasks) * 100) if total_tasks > 0 else 0
        self.progress_label.config(text=f"Progress: {progress}%")
        self.progress_bar["value"] = progress

    def show_graph(self):
        self.cursor.execute("SELECT status, COUNT(*) FROM progress GROUP BY status")
        data = self.cursor.fetchall()

        labels = [row[0] for row in data]
        counts = [row[1] for row in data]

        plt.figure(figsize=(6, 4))
        plt.pie(counts, labels=labels, autopct="%1.1f%%", startangle=90, colors=["red", "yellow", "green"])
        plt.title("Task Progress Distribution")
        plt.show()

    def clear_fields(self):
        self.task_entry.delete(0, tk.END)
        # self.desc_entry.delete(0, tk.END)
        self.status_dropdown.set("")

    def on_close(self, event):
        if event.widget == self.parent:
            self.conn.close()

if __name__ == "__main__":
    root = tk.Tk()
    app = ProgressTracker(root)
    root.mainloop()
