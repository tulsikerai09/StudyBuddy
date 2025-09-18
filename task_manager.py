import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

class TaskManager:
    def __init__(self, parent,go_back_callback=None):
        self.parent = parent  # Use parent frame instead of Tk window   
        self.go_back_callback = go_back_callback
        # Create a database connection for this instance
        self.conn = sqlite3.connect("study_desk.db")
        self.cursor = self.conn.cursor()

        # Create table if not exists
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS tasks (
                        id INTEGER PRIMARY KEY,
                        title TEXT,
                        description TEXT,
                        priority TEXT,
                        deadline TEXT,
                        completed INTEGER)''')
        self.conn.commit()

        # UI Components
        for widget in self.parent.winfo_children():
            widget.destroy()  # Clear previous widgets

        self.title_label = tk.Label(parent, text="Task Title:")
        self.title_label.pack()
        self.title_entry = tk.Entry(parent)
        self.title_entry.pack()

        self.desc_label = tk.Label(parent, text="Description:")
        self.desc_label.pack()
        self.desc_entry = tk.Entry(parent)
        self.desc_entry.pack()

        self.priority_label = tk.Label(parent, text="Priority:")
        self.priority_label.pack()
        self.priority_combo = ttk.Combobox(parent, values=["Low", "Medium", "High"])
        self.priority_combo.pack()

        self.deadline_label = tk.Label(parent, text="Deadline (YYYY-MM-DD):")
        self.deadline_label.pack()
        self.deadline_entry = tk.Entry(parent)
        self.deadline_entry.pack()

        self.add_button = tk.Button(parent, text="Add Task", command=self.add_task)
        self.add_button.pack()

        self.task_list = tk.Listbox(parent)
        self.task_list.pack(fill=tk.BOTH, expand=True)
        self.load_tasks()

        self.complete_button = tk.Button(parent, text="Mark as Completed", command=self.complete_task)
        self.complete_button.pack()

        self.delete_button = tk.Button(parent, text="Delete Task", command=self.delete_task)
        self.delete_button.pack()

        if self.go_back_callback:
            self.back_button = tk.Button(parent, text="Back", command=self.go_back_callback)
            self.back_button.pack(pady=10)

        self.parent.bind("<Destroy>", self.on_close)

    def add_task(self):
        title = self.title_entry.get()
        desc = self.desc_entry.get()
        priority = self.priority_combo.get()
        deadline = self.deadline_entry.get()

        if not title or not deadline:
            messagebox.showwarning("Warning", "Title and Deadline are required!")
            return

        self.cursor.execute("INSERT INTO tasks (title, description, priority, deadline, completed) VALUES (?, ?, ?, ?, ?)",
                            (title, desc, priority, deadline, 0))
        self.conn.commit()
        self.load_tasks()
        self.clear_fields()

    def load_tasks(self):
        self.task_list.delete(0, tk.END)
        self.cursor.execute("SELECT * FROM tasks WHERE completed=0 ORDER BY priority DESC")
        tasks = self.cursor.fetchall()
        print(tasks)
        for task in tasks:
            self.task_list.insert(tk.END, f"{task[1]} - {task[3]} - {task[4]}")

    def complete_task(self):
        selected = self.task_list.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Select a task first!")
            return

        task_text = self.task_list.get(selected)
        title = task_text.split(" - ")[0]

        self.cursor.execute("UPDATE tasks SET completed=1 WHERE title=?", (title,))
        self.conn.commit()
        self.load_tasks()

    def delete_task(self):
        selected = self.task_list.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Select a task first!")
            return

        task_text = self.task_list.get(selected)
        title = task_text.split(" - ")[0]

        self.cursor.execute("DELETE FROM tasks WHERE title=?", (title,))
        self.conn.commit()
        self.load_tasks()

    def clear_fields(self):
        self.title_entry.delete(0, tk.END)
        self.desc_entry.delete(0, tk.END)
        self.priority_combo.set("")
        self.deadline_entry.delete(0, tk.END)

    def on_close(self, event):
        """ Close database connection when UI is destroyed. """
        if event.widget == self.parent:
            self.conn.close()

if __name__ == "__main__":
    root = tk.Tk()
    app = TaskManager(root)
    root.mainloop()
