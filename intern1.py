import tkinter as tk
from tkinter import messagebox
import sqlite3
import time
import statistics
conn = sqlite3.connect("cyber_dna.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    username TEXT PRIMARY KEY,
    avg_typing_speed REAL
)
""")
conn.commit()
typing_times = []
press_time = 0

def key_press(event):
    global press_time
    press_time = time.time()
    
def key_release(event):
    release_time = time.time()
    duration = release_time - press_time
    typing_times.append(duration)
    
def register_user():
    username = username_entry.get()

    if username == "":
        messagebox.showerror("Error", "Enter username")
        return

    if len(typing_times) < 5:
        messagebox.showerror(
            "Error",
            "Type more to capture behavior"
        )
        return

    avg_speed = statistics.mean(typing_times)

    try:
        cursor.execute(
            "INSERT INTO users VALUES (?, ?)",
            (username, avg_speed)
        )
        conn.commit()

        messagebox.showinfo(
            "Success",
            f"User '{username}' registered successfully"
        )

    except:
        messagebox.showerror(
            "Error",
            "User already exists"
        )

def authenticate_user():
    username = username_entry.get()

    cursor.execute(
        "SELECT avg_typing_speed FROM users WHERE username=?",
        (username,)
    )

    result = cursor.fetchone()

    if result is None:
        messagebox.showerror(
            "Error",
            "User not found"
        )
        return

    if len(typing_times) < 5:
        messagebox.showerror(
            "Error",
            "Type more for authentication"
        )
        return

    stored_speed = result[0]
    current_speed = statistics.mean(typing_times)

    difference = abs(stored_speed - current_speed)

    result_text.delete(1.0, tk.END)

    result_text.insert(
        tk.END,
        f"Stored Speed : {stored_speed:.4f}\n"
    )

    result_text.insert(
        tk.END,
        f"Current Speed : {current_speed:.4f}\n"
    )

    result_text.insert(
        tk.END,
        f"Difference : {difference:.4f}\n\n"
    )

    if difference < 0.02:
        result_text.insert(
            tk.END,
            "✅ AUTHENTICATION SUCCESSFUL"
        )
    else:
        result_text.insert(
            tk.END,
            "❌ SUSPICIOUS USER DETECTED"
        )

def clear_data():
    global typing_times
    typing_times = []

    text_input.delete(1.0, tk.END)
    result_text.delete(1.0, tk.END)


root = tk.Tk()
root.title("Cyber DNA Authentication System")
root.geometry("700x500")
root.config(bg="#101820")

title = tk.Label(
    root,
    text="Cyber DNA Behaviour Authentication",
    font=("Arial", 20, "bold"),
    bg="#101820",
    fg="cyan"
)

title.pack(pady=15)

username_label = tk.Label(
    root,
    text="Username",
    font=("Arial", 12),
    bg="#101820",
    fg="white"
)

username_label.pack()

username_entry = tk.Entry(
    root,
    font=("Arial", 12),
    width=30
)

username_entry.pack(pady=10)

instruction = tk.Label(
    root,
    text="Type naturally in the box below",
    font=("Arial", 12),
    bg="#101820",
    fg="lightgreen"
)

instruction.pack()

text_input = tk.Text(
    root,
    height=6,
    width=60,
    font=("Consolas", 12)
)

text_input.pack(pady=10)

text_input.bind("<KeyPress>", key_press)
text_input.bind("<KeyRelease>", key_release)

button_frame = tk.Frame(root, bg="#101820")
button_frame.pack(pady=10)

register_btn = tk.Button(
    button_frame,
    text="Register",
    command=register_user,
    bg="green",
    fg="white",
    width=15,
    font=("Arial", 11, "bold")
)

register_btn.grid(row=0, column=0, padx=10)

auth_btn = tk.Button(
    button_frame,
    text="Authenticate",
    command=authenticate_user,
    bg="blue",
    fg="white",
    width=15,
    font=("Arial", 11, "bold")
)

auth_btn.grid(row=0, column=1, padx=10)

clear_btn = tk.Button(
    button_frame,
    text="Clear",
    command=clear_data,
    bg="red",
    fg="white",
    width=15,
    font=("Arial", 11, "bold")
)

clear_btn.grid(row=0, column=2, padx=10)

result_text = tk.Text(
    root,
    height=10,
    width=70,
    font=("Consolas", 11)
)

result_text.pack(pady=20)

root.mainloop()

conn.close()
