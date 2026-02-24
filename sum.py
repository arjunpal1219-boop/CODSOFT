import random
from tkinter import *

# Function to generate password
def generate():
    entry.delete(0, END)

    length = int(length_entry.get())

    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

    password = ""
    for i in range(length):
        password += random.choice(characters)

    entry.insert(0, password)

# GUI
root = Tk()
root.title("Simple Password Generator")
root.geometry("400x150")

Label(root, text="Password Length").pack()

length_entry = Entry(root)
length_entry.pack()

Button(root, text="Generate Password", command=generate).pack(pady=10)

entry = Entry(root, width=30)
entry.pack()

root.mainloop()