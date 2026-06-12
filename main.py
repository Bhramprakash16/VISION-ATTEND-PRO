import tkinter as tk
from tkinter import simpledialog
import subprocess
import csv

def run_enrollment():
    # Ask for student name
    student_name = simpledialog.askstring("Enroll Student", "Enter student name:")
    if student_name:
        log_message(f"Starting capture_faces.py for {student_name}...")
        subprocess.run(["python", "capture_faces.py", student_name])
        log_message(f"Enrollment finished for {student_name}.")
    else:
        log_message("Enrollment cancelled.")

def run_training():
    log_message("Starting train_model.py...")
    subprocess.run(["python", "train_model.py"])
    log_message("Training finished.")

def run_attendance():
    log_message("Starting live_attendance.py...")
    subprocess.run(["python", "live_attendance.py"])
    log_message("Attendance session finished.")

def view_report():
    log_message("Opening attendance.csv...")
    try:
        with open("attendance.csv", "r") as f:
            reader = csv.reader(f)
            for row in reader:
                log_message(f"{row[0]} - {row[1]}")
    except FileNotFoundError:
        log_message("No attendance log found yet.")

def logout():
    root.destroy()

def log_message(msg):
    console.insert(tk.END, f"[LOG]: {msg}\n")
    console.see(tk.END)

# Create main window
root = tk.Tk()
root.title("VisionAttend Pro v1.0")
root.geometry("800x500")
root.configure(bg="#1e1e1e")  # Dark background

# Sidebar frame
sidebar = tk.Frame(root, bg="#2d2d2d", width=200)
sidebar.pack(side="left", fill="y")

# Sidebar buttons
btn_capture = tk.Button(sidebar, text="Capture Face", command=run_enrollment,
                        bg="#3c3c3c", fg="white", font=("Arial", 12), relief="flat")
btn_capture.pack(fill="x", pady=5)

btn_train = tk.Button(sidebar, text="Train Model", command=run_training,
                      bg="#3c3c3c", fg="white", font=("Arial", 12), relief="flat")
btn_train.pack(fill="x", pady=5)

btn_camera = tk.Button(sidebar, text="Open Camera", command=run_attendance,
                       bg="#3c3c3c", fg="white", font=("Arial", 12), relief="flat")
btn_camera.pack(fill="x", pady=5)

btn_report = tk.Button(sidebar, text="View Report", command=view_report,
                       bg="#3c3c3c", fg="white", font=("Arial", 12), relief="flat")
btn_report.pack(fill="x", pady=5)

btn_logout = tk.Button(sidebar, text="Logout", command=logout,
                       bg="#3c3c3c", fg="white", font=("Arial", 12), relief="flat")
btn_logout.pack(fill="x", pady=5)

# Console area
console_frame = tk.Frame(root, bg="#1e1e1e")
console_frame.pack(side="right", fill="both", expand=True)

console_label = tk.Label(console_frame, text="System Console & Logs",
                         bg="#1e1e1e", fg="white", font=("Arial", 14, "bold"))
console_label.pack(anchor="w", padx=10, pady=5)

console = tk.Text(console_frame, bg="#000000", fg="lime", font=("Consolas", 12))
console.pack(fill="both", expand=True, padx=10, pady=10)

# Initial log
log_message("Ready for operations.")

root.mainloop()
