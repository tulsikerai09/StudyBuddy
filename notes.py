import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext

class NotesOrganizer:
    def __init__(self, parent, go_back_callback=None):
        self.parent = parent  # Use parent frame instead of Tk window
        self.go_back_callback = go_back_callback
        
        # Create a database connection for this instance
        self.conn = sqlite3.connect("study_desk.db")
        self.cursor = self.conn.cursor()

        # Create table if not exists
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS notes (
                                id INTEGER PRIMARY KEY,
                                title TEXT,
                                subject TEXT,
                                content TEXT)''')
        self.conn.commit()

        # UI Components
        for widget in self.parent.winfo_children():
            widget.destroy()  # Clear previous widgets

        self.title_label = tk.Label(parent, text="Note Title:")
        self.title_label.pack()
        self.title_entry = tk.Entry(parent)
        self.title_entry.pack(fill=tk.X)

        self.subject_label = tk.Label(parent, text="Subject:")
        self.subject_label.pack()
        self.subject_entry = tk.Entry(parent)
        self.subject_entry.pack(fill=tk.X)

        self.content_label = tk.Label(parent, text="Content:")
        self.content_label.pack()
        self.content_text = scrolledtext.ScrolledText(parent, height=10)
        self.content_text.pack(fill=tk.BOTH, expand=True)

        self.add_button = tk.Button(parent, text="Save Note", command=self.save_note)
        self.add_button.pack()

        self.notes_list = tk.Listbox(parent)
        self.notes_list.pack(fill=tk.BOTH, expand=True)
        self.notes_list.bind("<Double-Button-1>", self.load_selected_note)
        self.load_notes()

        self.delete_button = tk.Button(parent, text="Delete Note", command=self.delete_note)
        self.delete_button.pack()

        if self.go_back_callback:
            self.back_button = tk.Button(parent, text="Back", command=self.go_back_callback)
            self.back_button.pack(pady=10)  # Space below delete button

        self.parent.bind("<Destroy>", self.on_close)

    def save_note(self):
        title = self.title_entry.get()
        subject = self.subject_entry.get()
        content = self.content_text.get("1.0", tk.END).strip()

        if not title or not content:
            messagebox.showwarning("Warning", "Title and content cannot be empty!")
            return

        self.cursor.execute("INSERT INTO notes (title, subject, content) VALUES (?, ?, ?)", (title, subject, content))
        self.conn.commit()
        self.load_notes()
        self.clear_fields()

    def load_notes(self):
        self.notes_list.delete(0, tk.END)
        self.cursor.execute("SELECT * FROM notes ORDER BY subject")
        notes = self.cursor.fetchall()
        for note in notes:
            self.notes_list.insert(tk.END, f"{note[1]} ({note[2]})")

    def load_selected_note(self, event):
        selected = self.notes_list.curselection()
        if not selected:
            return

        note_text = self.notes_list.get(selected)
        title = note_text.split(" (")[0]

        self.cursor.execute("SELECT * FROM notes WHERE title=?", (title,))
        note = self.cursor.fetchone()

        if note:
            self.title_entry.delete(0, tk.END)
            self.title_entry.insert(0, note[1])
            self.subject_entry.delete(0, tk.END)
            self.subject_entry.insert(0, note[2])
            self.content_text.delete("1.0", tk.END)
            self.content_text.insert("1.0", note[3])

    def delete_note(self):
        selected = self.notes_list.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Select a note to delete!")
            return

        note_text = self.notes_list.get(selected)
        title = note_text.split(" (")[0]

        self.cursor.execute("DELETE FROM notes WHERE title=?", (title,))
        self.conn.commit()
        self.load_notes()

    def clear_fields(self):
        self.title_entry.delete(0, tk.END)
        self.subject_entry.delete(0, tk.END)
        self.content_text.delete("1.0", tk.END)

    def on_close(self, event):
        """ Close database connection when UI is destroyed. """
        if event.widget == self.parent:
            self.conn.close()

if __name__ == "__main__":
    root = tk.Tk()
    app = NotesOrganizer(root)
    root.mainloop()
