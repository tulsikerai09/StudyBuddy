# import sqlite3
# import tkinter as tk
# from tkinter import ttk, messagebox
# from datetime import date

# # Connect to SQLite database
# conn = sqlite3.connect("daily_planner.db")
# cursor = conn.cursor()

# # Create table if not exists
# cursor.execute('''CREATE TABLE IF NOT EXISTS tasks (
#                     id INTEGER PRIMARY KEY,
#                     task TEXT,
#                     priority TEXT,
#                     date TEXT,
#                     status TEXT)''')
# conn.commit()

# # Daily Planner Class
# class DailyPlanner:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("Daily Planner")
#         self.root.geometry("600x400")

#         # UI Components
#         self.task_label = tk.Label(root, text="Task:")
#         self.task_label.pack()
#         self.task_entry = tk.Entry(root)
#         self.task_entry.pack(fill=tk.X)

#         self.priority_label = tk.Label(root, text="Priority:")
#         self.priority_label.pack()
#         self.priority_var = tk.StringVar(value="Medium")
#         self.priority_dropdown = ttk.Combobox(root, textvariable=self.priority_var, values=["High", "Medium", "Low"])
#         self.priority_dropdown.pack()

#         self.add_button = tk.Button(root, text="Add Task", command=self.add_task)
#         self.add_button.pack()

#         self.task_list = tk.Listbox(root)
#         self.task_list.pack(fill=tk.BOTH, expand=True)
#         self.task_list.bind("<Double-Button-1>", self.toggle_task_status)

#         self.delete_button = tk.Button(root, text="Delete Task", command=self.delete_task)
#         self.delete_button.pack()

#         self.load_tasks()

#     def add_task(self):
#         task = self.task_entry.get()
#         priority = self.priority_var.get()
#         today = str(date.today())

#         if not task:
#             messagebox.showwarning("Warning", "Task cannot be empty!")
#             return

#         cursor.execute("INSERT INTO tasks (task, priority, date, status) VALUES (?, ?, ?, ?)", 
#                        (task, priority, today, "Pending"))
#         conn.commit()
#         self.load_tasks()
#         self.task_entry.delete(0, tk.END)

#     def load_tasks(self):
#         self.task_list.delete(0, tk.END)
#         cursor.execute("SELECT * FROM tasks ORDER BY priority DESC, date")
#         tasks = cursor.fetchall()
#         for task in tasks:
#             status = "✅" if task[4] == "Completed" else "❌"
#             self.task_list.insert(tk.END, f"{task[1]} - {task[2]} [{status}]")

#     def toggle_task_status(self, event):
#         selected = self.task_list.curselection()
#         if not selected:
#             return

#         task_text = self.task_list.get(selected)
#         task_name = task_text.split(" - ")[0]

#         cursor.execute("SELECT * FROM tasks WHERE task=?", (task_name,))
#         task = cursor.fetchone()
#         new_status = "Completed" if task[4] == "Pending" else "Pending"

#         cursor.execute("UPDATE tasks SET status=? WHERE id=?", (new_status, task[0]))
#         conn.commit()
#         self.load_tasks()

#     def delete_task(self):
#         selected = self.task_list.curselection()
#         if not selected:
#             messagebox.showwarning("Warning", "Select a task to delete!")
#             return

#         task_text = self.task_list.get(selected)
#         task_name = task_text.split(" - ")[0]

#         cursor.execute("DELETE FROM tasks WHERE task=?", (task_name,))
#         conn.commit()
#         self.load_tasks()

# # Run the Application
# root = tk.Tk()
# app = DailyPlanner(root)
# root.mainloop()

# # Close database connection when the app exits
# conn.close()


# # import sqlite3
# # import tkinter as tk
# # from tkinter import ttk, messagebox
# # from datetime import date

# # class DailyPlanner:
# #     def __init__(self, parent, go_back_callback=None):
# #         self.parent = parent
# #         self.go_back_callback = go_back_callback
# #         self.conn = sqlite3.connect("study_desk.db")
# #         self.cursor = self.conn.cursor()
        
# #         # Create table if not exists
# #         self.cursor.execute('''CREATE TABLE IF NOT EXISTS tasks (
# #                             id INTEGER PRIMARY KEY,
# #                             title TEXT,
# #                             description TEXT,
# #                             priority TEXT,
# #                             deadline TEXT,
# #                             completed INTEGER)''')
# #         self.conn.commit()
        
# #         # UI Components
# #         for widget in self.parent.winfo_children():
# #             widget.destroy()
        
# #         self.title_label = tk.Label(parent, text="Task Title:")
# #         self.title_label.pack()
# #         self.title_entry = tk.Entry(parent)
# #         self.title_entry.pack()
        
# #         self.desc_label = tk.Label(parent, text="Description:")
# #         self.desc_label.pack()
# #         self.desc_entry = tk.Entry(parent)
# #         self.desc_entry.pack()
        
# #         self.priority_label = tk.Label(parent, text="Priority:")
# #         self.priority_label.pack()
# #         self.priority_combo = ttk.Combobox(parent, values=["Low", "Medium", "High"])
# #         self.priority_combo.pack()
        
# #         self.deadline_label = tk.Label(parent, text="Deadline (YYYY-MM-DD):")
# #         self.deadline_label.pack()
# #         self.deadline_entry = tk.Entry(parent)
# #         self.deadline_entry.pack()
        
# #         self.add_button = tk.Button(parent, text="Add Task", command=self.add_task)
# #         self.add_button.pack()
        
# #         self.task_list = tk.Listbox(parent)
# #         self.task_list.pack(fill=tk.BOTH, expand=True)
# #         self.load_tasks()
        
# #         self.complete_button = tk.Button(parent, text="Mark as Completed", command=self.complete_task)
# #         self.complete_button.pack()
        
# #         self.delete_button = tk.Button(parent, text="Delete Task", command=self.delete_task)
# #         self.delete_button.pack()
        
# #         if self.go_back_callback:
# #             self.back_button = tk.Button(parent, text="Back", command=self.go_back_callback)
# #             self.back_button.pack(pady=10)
        
# #         self.parent.bind("<Destroy>", self.on_close)
    
# #     def add_task(self):
# #         title = self.title_entry.get()
# #         desc = self.desc_entry.get()
# #         priority = self.priority_combo.get()
# #         deadline = self.deadline_entry.get()
        
# #         if not title or not deadline:
# #             messagebox.showwarning("Warning", "Title and Deadline are required!")
# #             return
        
# #         self.cursor.execute("INSERT INTO tasks (title, description, priority, deadline, completed) VALUES (?, ?, ?, ?, ?)",
# #                             (title, desc, priority, deadline, 0))
# #         self.conn.commit()
# #         self.load_tasks()
# #         self.clear_fields()
    
# #     def load_tasks(self):
# #         self.task_list.delete(0, tk.END)
# #         self.cursor.execute("SELECT * FROM tasks WHERE completed=0 ORDER BY priority DESC")
# #         tasks = self.cursor.fetchall()
# #         for task in tasks:
# #             self.task_list.insert(tk.END, f"{task[1]} - {task[3]} - {task[4]}")
    
# #     def complete_task(self):
# #         selected = self.task_list.curselection()
# #         if not selected:
# #             messagebox.showwarning("Warning", "Select a task first!")
# #             return
        
# #         task_text = self.task_list.get(selected)
# #         title = task_text.split(" - ")[0]
        
# #         self.cursor.execute("UPDATE tasks SET completed=1 WHERE title=?", (title,))
# #         self.conn.commit()
# #         self.load_tasks()
    
# #     def delete_task(self):
# #         selected = self.task_list.curselection()
# #         if not selected:
# #             messagebox.showwarning("Warning", "Select a task first!")
# #             return
        
# #         task_text = self.task_list.get(selected)
# #         title = task_text.split(" - ")[0]
        
# #         self.cursor.execute("DELETE FROM tasks WHERE title=?", (title,))
# #         self.conn.commit()
# #         self.load_tasks()
    
# #     def clear_fields(self):
# #         self.title_entry.delete(0, tk.END)
# #         self.desc_entry.delete(0, tk.END)
# #         self.priority_combo.set("")
# #         self.deadline_entry.delete(0, tk.END)
    
# #     def on_close(self, event):
# #         if event.widget == self.parent:
# #             self.conn.close()

# # if __name__ == "__main__":
# #     root = tk.Tk()
# #     app = DailyPlanner(root)
# #     root.mainloop()