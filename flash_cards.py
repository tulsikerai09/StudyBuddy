# import sqlite3
# import tkinter as tk
# from tkinter import messagebox
# import random

# # Connect to SQLite database
# conn = sqlite3.connect("flashcards.db")
# cursor = conn.cursor()

# # Create table if not exists
# cursor.execute('''CREATE TABLE IF NOT EXISTS flashcards (
#                     id INTEGER PRIMARY KEY,
#                     subject TEXT,
#                     question TEXT,
#                     answer TEXT)''')
# conn.commit()

# # Flashcards Class
# class FlashcardApp:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("Flashcards for Quick Revision")
#         self.root.geometry("500x400")

#         # UI Components
#         self.subject_label = tk.Label(root, text="Subject:")
#         self.subject_label.pack()
#         self.subject_entry = tk.Entry(root)
#         self.subject_entry.pack(fill=tk.X)

#         self.question_label = tk.Label(root, text="Question:")
#         self.question_label.pack()
#         self.question_entry = tk.Entry(root)
#         self.question_entry.pack(fill=tk.X)

#         self.answer_label = tk.Label(root, text="Answer:")
#         self.answer_label.pack()
#         self.answer_entry = tk.Entry(root)
#         self.answer_entry.pack(fill=tk.X)

#         self.add_button = tk.Button(root, text="Add Flashcard", command=self.add_flashcard)
#         self.add_button.pack()

#         self.next_button = tk.Button(root, text="Next Card", command=self.next_flashcard)
#         self.next_button.pack()

#         self.flip_button = tk.Button(root, text="Flip Card", command=self.flip_card)
#         self.flip_button.pack()

#         self.delete_button = tk.Button(root, text="Delete Flashcard", command=self.delete_flashcard)
#         self.delete_button.pack()

#         self.card_display = tk.Label(root, text="Press 'Next Card' to start!", font=("Arial", 16), wraplength=400)
#         self.card_display.pack(pady=20)

#         self.current_card = None
#         self.show_question = True
#         self.load_flashcards()

#     def add_flashcard(self):
#         subject = self.subject_entry.get()
#         question = self.question_entry.get()
#         answer = self.answer_entry.get()

#         if not subject or not question or not answer:
#             messagebox.showwarning("Warning", "All fields are required!")
#             return

#         cursor.execute("INSERT INTO flashcards (subject, question, answer) VALUES (?, ?, ?)",
#                        (subject, question, answer))
#         conn.commit()
#         self.load_flashcards()
#         self.clear_fields()

#     def load_flashcards(self):
#         cursor.execute("SELECT * FROM flashcards ORDER BY RANDOM()")
#         self.flashcards = cursor.fetchall()

#     def next_flashcard(self):
#         if not self.flashcards:
#             self.card_display.config(text="No flashcards available.")
#             return

#         self.current_card = random.choice(self.flashcards)
#         self.show_question = True
#         self.card_display.config(text=self.current_card[2])  # Show question

#     def flip_card(self):
#         if self.current_card:
#             if self.show_question:
#                 self.card_display.config(text=self.current_card[3])  # Show answer
#             else:
#                 self.card_display.config(text=self.current_card[2])  # Show question
#             self.show_question = not self.show_question

#     def delete_flashcard(self):
#         if self.current_card:
#             cursor.execute("DELETE FROM flashcards WHERE id=?", (self.current_card[0],))
#             conn.commit()
#             self.load_flashcards()
#             self.next_flashcard()

#     def clear_fields(self):
#         self.subject_entry.delete(0, tk.END)
#         self.question_entry.delete(0, tk.END)
#         self.answer_entry.delete(0, tk.END)

# # Run the Application
# root = tk.Tk()
# app = FlashcardApp(root)
# root.mainloop()

# # Close database connection when the app exits
# conn.close()


import sqlite3
import tkinter as tk
from tkinter import messagebox
import random

class FlashcardApp:
    def __init__(self, parent, go_back_callback=None):
        self.parent = parent  # Use parent frame instead of Tk window
        self.go_back_callback = go_back_callback
        
        # Create a database connection for this instance
        self.conn = sqlite3.connect("study_desk.db")
        self.cursor = self.conn.cursor()

        # Create table if not exists
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS flashcards (
                                id INTEGER PRIMARY KEY,
                                subject TEXT,
                                question TEXT,
                                answer TEXT)''')
        self.conn.commit()

        # UI Components
        for widget in self.parent.winfo_children():
            widget.destroy()  # Clear previous widgets

        self.subject_label = tk.Label(parent, text="Subject:")
        self.subject_label.pack()
        self.subject_entry = tk.Entry(parent)
        self.subject_entry.pack(fill=tk.X)

        self.question_label = tk.Label(parent, text="Question:")
        self.question_label.pack()
        self.question_entry = tk.Entry(parent)
        self.question_entry.pack(fill=tk.X)

        self.answer_label = tk.Label(parent, text="Answer:")
        self.answer_label.pack()
        self.answer_entry = tk.Entry(parent)
        self.answer_entry.pack(fill=tk.X)

        self.add_button = tk.Button(parent, text="Add Flashcard", command=self.add_flashcard)
        self.add_button.pack()

        self.next_button = tk.Button(parent, text="Next Card", command=self.next_flashcard)
        self.next_button.pack()

        self.flip_button = tk.Button(parent, text="Flip Card", command=self.flip_card)
        self.flip_button.pack()

        self.delete_button = tk.Button(parent, text="Delete Flashcard", command=self.delete_flashcard)
        self.delete_button.pack()

        if self.go_back_callback:
            self.back_button = tk.Button(parent, text="Back", command=self.go_back_callback)
            self.back_button.pack(pady=10)  # Space below delete button

        self.card_display = tk.Label(parent, text="Press 'Next Card' to start!", font=("Arial", 16), wraplength=400)
        self.card_display.pack(pady=20)

        self.current_card = None
        self.show_question = True
        self.load_flashcards()
        
        self.parent.bind("<Destroy>", self.on_close)

    def add_flashcard(self):
        subject = self.subject_entry.get()
        question = self.question_entry.get()
        answer = self.answer_entry.get()

        if not subject or not question or not answer:
            messagebox.showwarning("Warning", "All fields are required!")
            return

        self.cursor.execute("INSERT INTO flashcards (subject, question, answer) VALUES (?, ?, ?)",
                            (subject, question, answer))
        self.conn.commit()
        self.load_flashcards()
        self.clear_fields()

    def load_flashcards(self):
        self.cursor.execute("SELECT * FROM flashcards ORDER BY RANDOM()")
        self.flashcards = self.cursor.fetchall()

    def next_flashcard(self):
        if not self.flashcards:
            self.card_display.config(text="No flashcards available.")
            return

        self.current_card = random.choice(self.flashcards)
        self.show_question = True
        self.card_display.config(text=self.current_card[2])  # Show question

    def flip_card(self):
        if self.current_card:
            if self.show_question:
                self.card_display.config(text=self.current_card[3])  # Show answer
            else:
                self.card_display.config(text=self.current_card[2])  # Show question
            self.show_question = not self.show_question

    def delete_flashcard(self):
        if self.current_card:
            self.cursor.execute("DELETE FROM flashcards WHERE id=?", (self.current_card[0],))
            self.conn.commit()
            self.load_flashcards()
            self.next_flashcard()

    def clear_fields(self):
        self.subject_entry.delete(0, tk.END)
        self.question_entry.delete(0, tk.END)
        self.answer_entry.delete(0, tk.END)

    def on_close(self, event):
        """ Close database connection when UI is destroyed. """
        if event.widget == self.parent:
            self.conn.close()

# Run Flashcard App only if executed directly
if __name__ == "__main__":
    root = tk.Tk()
    app = FlashcardApp(root)
    root.mainloop()
