import tkinter as tk
import random

# Main window
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("400x300")
root.config(bg="#f2f2f2")

# Generate random number
number_to_guess = random.randint(1, 100)

# Functions
def check_guess():
    try:
        guess = int(entry.get())
        if guess < number_to_guess:
            result_label.config(text="Too low! Try again.", fg="orange")
        elif guess > number_to_guess:
            result_label.config(text="Too high! Try again.", fg="orange")
        else:
            result_label.config(text="🎉 Correct! You guessed it!", fg="green")
    except ValueError:
        result_label.config(text="Enter a valid number!", fg="red")

# Widgets
title_label = tk.Label(root, text="Guess the Number (1-100)", font=("Arial", 16), bg="#f2f2f2")
title_label.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 14), justify="center")
entry.pack(pady=10)

guess_btn = tk.Button(root, text="Guess", command=check_guess, font=("Arial", 14), bg="#4CAF50", fg="white")
guess_btn.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 14), bg="#f2f2f2")
result_label.pack(pady=10)

root.mainloop()
