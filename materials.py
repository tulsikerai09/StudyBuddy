import sqlite3
import tkinter as tk
from tkinter import filedialog, messagebox
import webbrowser
import os


# Study Material Storage Class
class StudyMaterialStorage:
    def __init__(self, parent, go_back_callback=None):
        self.parent = parent
        self.go_back_callback = go_back_callback
        self.conn = sqlite3.connect("study_desk.db")
        self.cursor = self.conn.cursor()

        self.cursor.execute('''CREATE TABLE IF NOT EXISTS materials (
                    id INTEGER PRIMARY KEY,
                    title TEXT,
                    subject TEXT,
                    file_path TEXT,
                    link TEXT)''')
        self.conn.commit()

        for widget in self.parent.winfo_children():
            widget.destroy()
        

        # UI Components
        self.title_label = tk.Label(parent, text="Material Title:")
        self.title_label.pack()
        self.title_entry = tk.Entry(parent)
        self.title_entry.pack(fill=tk.X)

        self.subject_label = tk.Label(parent, text="Subject:")
        self.subject_label.pack()
        self.subject_entry = tk.Entry(parent)
        self.subject_entry.pack(fill=tk.X)

        self.file_button = tk.Button(parent, text="Select File", command=self.select_file)
        self.file_button.pack()

        self.link_label = tk.Label(parent, text="Or Enter a Link:")
        self.link_label.pack()
        self.link_entry = tk.Entry(parent)
        self.link_entry.pack(fill=tk.X)

        self.add_button = tk.Button(parent, text="Add Material", command=self.add_material)
        self.add_button.pack()

        self.search_entry = tk.Entry(parent)
        self.search_entry.pack(fill=tk.X)
        self.search_entry.bind("<KeyRelease>", self.search_materials)

        self.material_list = tk.Listbox(parent)
        self.material_list.pack(fill=tk.BOTH, expand=True)
        self.material_list.bind("<Double-Button-1>", self.open_material)

        self.delete_button = tk.Button(parent, text="Delete Material", command=self.delete_material)
        self.delete_button.pack()

        self.load_materials()

        if self.go_back_callback:
            self.back_button = tk.Button(parent, text="Back", command=self.go_back_callback)
            self.back_button.pack(pady=10)  # Space below delete button

        self.parent.bind("<Destroy>", self.on_close)

    def select_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("PDF Files", ".pdf"), ("All Files", ".*")])
        if file_path:
            self.link_entry.delete(0, tk.END)
            self.link_entry.insert(0, file_path)

    def add_material(self):
        title = self.title_entry.get()
        subject = self.subject_entry.get()
        file_path = self.link_entry.get()
        link = None

        if not title or not subject:
            messagebox.showwarning("Warning", "Title and Subject are required!")
            return

        if file_path.startswith("http"):
            link = file_path
            file_path = None

        self.cursor.execute("INSERT INTO materials (title, subject, file_path, link) VALUES (?, ?, ?, ?)",
                       (title, subject, file_path, link))
        self.conn.commit()
        self.load_materials()
        self.clear_fields()

    def load_materials(self):
        self.material_list.delete(0, tk.END)
        self.cursor.execute("SELECT * FROM materials ORDER BY subject")
        materials = self.cursor.fetchall()
        for material in materials:
            self.material_list.insert(tk.END, f"{material[1]} ({material[2]})")

    def open_material(self, event):
        selected = self.material_list.curselection()
        if not selected:
            return

        material_text = self.material_list.get(selected)
        title = material_text.split(" (")[0]

        self.cursor.execute("SELECT * FROM materials WHERE title=?", (title,))
        material = self.cursor.fetchone()

        if material:
            if material[3]:  # File Path
                os.startfile(material[3])
            elif material[4]:  # Web Link
                webbrowser.open(material[4])

    def delete_material(self):
        selected = self.material_list.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Select a material to delete!")
            return

        material_text = self.material_list.get(selected)
        title = material_text.split(" (")[0]

        self.cursor.execute("DELETE FROM materials WHERE title=?", (title,))
        self.conn.commit()
        self.load_materials()

    def search_materials(self, event):
        query = self.search_entry.get().lower()
        self.material_list.delete(0, tk.END)
        
        self.cursor.execute("SELECT * FROM materials WHERE LOWER(title) LIKE ? OR LOWER(subject) LIKE ?", ('%'+query+'%', '%'+query+'%'))
        materials = self.cursor.fetchall()

        for material in materials:
            self.material_list.insert(tk.END, f"{material[1]} ({material[2]})")

    def clear_fields(self):
        self.title_entry.delete(0, tk.END)
        self.subject_entry.delete(0, tk.END)
        self.link_entry.delete(0, tk.END)

    def on_close(self, event):
        if event.widget == self.parent:
            self.conn.close()

# Run the Application
if __name__ == "__main__":
    root = tk.Tk()
    app = StudyMaterialStorage(root)
    root.mainloop()

