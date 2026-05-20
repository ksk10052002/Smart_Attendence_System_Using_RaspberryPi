import tkinter as tk
from tkinter import messagebox
import os
import subprocess
import csv

# ---------------- WINDOW ----------------

root = tk.Tk()

root.title("Face Attendance System")

root.geometry("500x500")

root.config(bg="#1e1e1e")

# ---------------- TITLE ----------------

title = tk.Label(
    root,
    text="FACE ATTENDANCE SYSTEM",
    font=("Arial", 20, "bold"),
    bg="#1e1e1e",
    fg="white"
)

title.pack(pady=20)

# ---------------- NAME ----------------

name_label = tk.Label(
    root,
    text="Student Name",
    font=("Arial", 12),
    bg="#1e1e1e",
    fg="white"
)

name_label.pack()

name_entry = tk.Entry(
    root,
    font=("Arial", 12),
    width=30
)

name_entry.pack(pady=10)

# ---------------- ID ----------------

id_label = tk.Label(
    root,
    text="Student ID",
    font=("Arial", 12),
    bg="#1e1e1e",
    fg="white"
)

id_label.pack()

id_entry = tk.Entry(
    root,
    font=("Arial", 12),
    width=30
)

id_entry.pack(pady=10)

# ---------------- FUNCTIONS ----------------

def capture_images():

    name = name_entry.get()

    sid = id_entry.get()

    if name == "" or sid == "":

        messagebox.showerror(
            "Error",
            "Please Enter Name and ID"
        )

        return

    os.environ["student_name"] = name

    os.environ["student_id"] = sid

    subprocess.run(["python", "capture_img.py"])

def train_model():

    subprocess.run(["python", "train_model.py"])

    messagebox.showinfo(
        "Success",
        "Model Trained Successfully"
    )

def start_attendance():

    subprocess.run(["python", "attendence.py"])

def open_csv():

    if os.path.exists("Attendance.csv"):

        os.startfile("Attendance.csv")

    else:

        messagebox.showerror(
            "Error",
            "Attendance File Not Found"
        )

# ---------------- BUTTONS ----------------

capture_btn = tk.Button(
    root,
    text="Capture Images",
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    width=20,
    height=2,
    command=capture_images
)

capture_btn.pack(pady=10)

train_btn = tk.Button(
    root,
    text="Train Model",
    font=("Arial", 12, "bold"),
    bg="#2196F3",
    fg="white",
    width=20,
    height=2,
    command=train_model
)

train_btn.pack(pady=10)

attendance_btn = tk.Button(
    root,
    text="Start Attendance",
    font=("Arial", 12, "bold"),
    bg="#FF9800",
    fg="white",
    width=20,
    height=2,
    command=start_attendance
)

attendance_btn.pack(pady=10)

csv_btn = tk.Button(
    root,
    text="Open Attendance CSV",
    font=("Arial", 12, "bold"),
    bg="#9C27B0",
    fg="white",
    width=20,
    height=2,
    command=open_csv
)

csv_btn.pack(pady=10)

exit_btn = tk.Button(
    root,
    text="Exit",
    font=("Arial", 12, "bold"),
    bg="#f44336",
    fg="white",
    width=20,
    height=2,
    command=root.destroy
)

exit_btn.pack(pady=20)

# ---------------- RUN ----------------

root.mainloop()