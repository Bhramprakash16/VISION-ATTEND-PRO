import tkinter as tk
from tkinter import messagebox
import subprocess

# Dummy credentials (you can replace with database or file check)
VALID_USERNAME = "admin"
VALID_PASSWORD = "1234"

def check_login():
    username = entry_user.get()
    password = entry_pass.get()

    if username == VALID_USERNAME and password == VALID_PASSWORD:
        messagebox.showinfo("Login Success", "Welcome to VisionAttend Pro!")
        root.destroy()
        subprocess.run(["python", "main.py"])  # Launch dashboard after login
    else:
        messagebox.showerror("Login Failed", "Invalid username or password.")

# Create login window
root = tk.Tk()
root.title("VisionAttend Pro v1.0 - Login")
root.geometry("400x250")
root.configure(bg="#1e1e1e")

# Heading
label = tk.Label(root, text="SYSTEM LOGIN", font=("Arial", 18, "bold"),
                 bg="#1e1e1e", fg="white")
label.pack(pady=20)

# Username
tk.Label(root, text="Username", font=("Arial", 12),
         bg="#1e1e1e", fg="white").pack()
entry_user = tk.Entry(root, font=("Arial", 12))
entry_user.pack(pady=5)

# Password
tk.Label(root, text="Password", font=("Arial", 12),
         bg="#1e1e1e", fg="white").pack()
entry_pass = tk.Entry(root, font=("Arial", 12), show="*")
entry_pass.pack(pady=5)

# Login button
btn_login = tk.Button(root, text="LOGIN", font=("Arial", 14),
                      bg="#0078D7", fg="white", width=15, command=check_login)
btn_login.pack(pady=20)

root.mainloop()
