import tkinter as tk
from tkinter import messagebox
import random
import string
from src.password_checker import check_password_strength

# ---------------- Password Generator ---------------- #
def generate_password():
    length = length_entry.get()

    if not length.isdigit():
        messagebox.showerror("Error", "Please enter a valid number")
        return

    length = int(length)
    chars = string.ascii_letters + string.digits + "!@#$%^&*()"
    password = ''.join(random.choice(chars) for _ in range(length))

    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

# ---------------- Strength Checker ---------------- #
def check_strength():
    password = password_entry.get()

    if password == "":
        messagebox.showerror("Error", "Password field is empty")
        return

    strength = check_password_strength(password)

    if strength == "Weak":
        result_label.config(
            text="Password Strength: WEAK",
            fg="red"
        )
    elif strength == "Medium":
        result_label.config(
            text="Password Strength: MEDIUM",
            fg="orange"
        )
    else:
        result_label.config(
            text="Password Strength: STRONG",
            fg="green"
        )

# ---------------- GUI Window ---------------- #
root = tk.Tk()
root.title("Password Generator & Strength Checker")
root.geometry("420x320")
root.resizable(False, False)

# ---------------- UI Elements ---------------- #
tk.Label(root, text="🔐 Password AI Tool", font=("Arial", 16, "bold")).pack(pady=10)

tk.Label(root, text="Enter Password or Generate One").pack()

password_entry = tk.Entry(root, width=35, font=("Arial", 12))
password_entry.pack(pady=5)

tk.Label(root, text="Password Length (for generation)").pack()
length_entry = tk.Entry(root, width=10)
length_entry.pack(pady=5)

tk.Button(root, text="Generate Password", command=generate_password).pack(pady=5)
tk.Button(root, text="Check Strength", command=check_strength).pack(pady=5)

result_label = tk.Label(root, text="", font=("Arial", 12, "bold"), fg="black")
result_label.pack(pady=15)

tk.Label(root, text="AI-based Password Classification", fg="gray").pack(side="bottom")

# ---------------- Run App ---------------- #
root.mainloop()
