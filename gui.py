import tkinter as tk
from tkinter import filedialog
from organizer import organize_files


def select_folder():
    folder = filedialog.askdirectory()

    if folder:
        organize_files(folder)
        status_label.config(text="Files Organized Successfully")


root = tk.Tk()
root.title("AI Smart File Organizer")
root.geometry("400x250")

heading = tk.Label(root, text="AI Smart File Organizer", font=("Arial", 16))
heading.pack(pady=20)

button = tk.Button(root, text="Select Folder", command=select_folder)
button.pack(pady=20)

status_label = tk.Label(root, text="")
status_label.pack(pady=10)

root.mainloop()