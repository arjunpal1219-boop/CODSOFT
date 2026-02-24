import random
from tkinter import *

choices = ["Rock", "Paper", "Scissors"]

user_score = 0
computer_score = 0

def play(user_choice):
    global user_score, computer_score

    computer_choice = random.choice(choices)
    computer_label.config(text="Computer chose: " + computer_choice)

    if user_choice == computer_choice:
        result_label.config(text="It's a Tie!", fg="orange")

    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):

        user_score += 1
        result_label.config(text="You Win! 🎉", fg="green")

    else:
        computer_score += 1
        result_label.config(text="Computer Wins! 😢", fg="red")

    score_label.config(text=f"Score → You: {user_score}  |  Computer: {computer_score}")


def reset_game():
    global user_score, computer_score
    user_score = 0
    computer_score = 0
    score_label.config(text="Score → You: 0  |  Computer: 0")
    result_label.config(text="")
    computer_label.config(text="")


# GUI
root = Tk()
root.title("Rock Paper Scissors Game")
root.geometry("450x400")
root.configure(bg="#1e1e2f")

title = Label(root, text="Rock Paper Scissors", 
              font=("Arial", 20, "bold"), 
              bg="#1e1e2f", fg="white")
title.pack(pady=15)

button_frame = Frame(root, bg="#1e1e2f")
button_frame.pack(pady=10)

Button(button_frame, text="🪨 Rock", width=12, font=("Arial", 12),
       bg="#4CAF50", fg="white",
       command=lambda: play("Rock")).grid(row=0, column=0, padx=10)

Button(button_frame, text="📄 Paper", width=12, font=("Arial", 12),
       bg="#2196F3", fg="white",
       command=lambda: play("Paper")).grid(row=0, column=1, padx=10)

Button(button_frame, text="✂ Scissors", width=12, font=("Arial", 12),
       bg="#f44336", fg="white",
       command=lambda: play("Scissors")).grid(row=0, column=2, padx=10)

computer_label = Label(root, text="", font=("Arial", 12),
                       bg="#1e1e2f", fg="white")
computer_label.pack(pady=15)

result_label = Label(root, text="", font=("Arial", 14, "bold"),
                     bg="#1e1e2f")
result_label.pack(pady=5)

score_label = Label(root, text="Score → You: 0  |  Computer: 0",
                    font=("Arial", 12),
                    bg="#1e1e2f", fg="yellow")
score_label.pack(pady=10)

Button(root, text="Reset Game", font=("Arial", 11),
       bg="white", command=reset_game).pack(pady=10)

root.mainloop()