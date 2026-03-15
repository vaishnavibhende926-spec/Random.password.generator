import random
import string
import tkinter as tk
from tkinter import messagebox

# Function to generate password
def generate_password():
    length = length_entry.get()

    if length == "":
        messagebox.showerror("Error", "Enter password length")
        return

    length = int(length)

    characters = ""

    if var_letters.get():
        characters += string.ascii_letters

    if var_numbers.get():
        characters += string.digits

    if var_symbols.get():
        characters += string.punctuation

    if characters == "":
        messagebox.showerror("Error", "Select at least one option")
        return

    password = "".join(random.choice(characters) for i in range(length))

    result_entry.delete(0, tk.END)
    result_entry.insert(0, password)


# Copy password
def copy_password():
    password = result_entry.get()
    root.clipboard_clear()
    root.clipboard_append(password)
    messagebox.showinfo("Copied", "Password copied to clipboard!")


# GUI Window
root = tk.Tk()
root.title("Random Password Generator")
root.geometry("400x300")

# Password length
tk.Label(root, text="Password Length").pack()
length_entry = tk.Entry(root)
length_entry.pack()

# Options
var_letters = tk.IntVar()
var_numbers = tk.IntVar()
var_symbols = tk.IntVar()

tk.Checkbutton(root, text="Include Letters", variable=var_letters).pack()
tk.Checkbutton(root, text="Include Numbers", variable=var_numbers).pack()
tk.Checkbutton(root, text="Include Symbols", variable=var_symbols).pack()

# Generate button
tk.Button(root, text="Generate Password", command=generate_password).pack(pady=10)

# Result box
result_entry = tk.Entry(root, width=30)
result_entry.pack()

# Copy button
tk.Button(root, text="Copy Password", command=copy_password).pack(pady=10)

root.mainloop()