import tkinter as tk
import random


class GuessingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Number Guessing Game")
        self.root.geometry("400x300")
        self.root.configure(bg="#f7d794")

        self.start_new_game()

        self.title_label = tk.Label(root, text="🎲 Guess the Number (1-100)",
                                    font=("Segoe UI", 16, "bold"), bg="#f7d794", fg="#0b2052")
        self.title_label.pack(pady=10)

        self.entry = tk.Entry(root, font=("Segoe UI", 14))
        self.entry.pack(pady=10)
        self.entry.bind("<Return>", lambda e: self.check_guess())

        self.button = tk.Button(root, text="Submit Guess", command=self.check_guess,
                                font=("Segoe UI", 12), bg="#4ecdc4", fg="white")
        self.button.pack(pady=6)

        self.reset_button = tk.Button(root, text="Reset", command=self.start_new_game,
                                      font=("Segoe UI", 10))
        self.reset_button.pack(pady=2)

        self.feedback = tk.Label(root, text="", font=("Segoe UI", 12), bg="#f7d794", fg="#1a1a1a")
        self.feedback.pack(pady=8)

        self.attempts_label = tk.Label(root, text="Attempts: 0", font=("Segoe UI", 12),
                                       bg="#f7d794", fg="#1a1a1a")
        self.attempts_label.pack(pady=4)

        self.entry.focus_set()

    def start_new_game(self):
        self.secret_number = random.randint(1, 100)
        self.attempts = 0
        try:
            self.attempts_label.config(text="Attempts: 0")
            self.feedback.config(text="")
            self.button.config(state="normal")
            self.entry.config(state="normal")
            self.entry.delete(0, tk.END)
            self.entry.focus_set()
        except Exception:
            pass

    def check_guess(self):
        val = self.entry.get().strip()
        try:
            guess = int(val)
        except ValueError:
            self.feedback.config(text="Please enter a valid integer!")
            return

        if not (1 <= guess <= 100):
            self.feedback.config(text="Guess must be between 1 and 100.")
            return

        self.attempts += 1
        if guess < self.secret_number:
            self.feedback.config(text="Too low! Try again 🔽")
        elif guess > self.secret_number:
            self.feedback.config(text="Too high! Try again 🔼")
        else:
            self.feedback.config(text=f"🎉 Correct! The number was {self.secret_number}")
            self.button.config(state="disabled")
            self.entry.config(state="disabled")

        self.attempts_label.config(text=f"Attempts: {self.attempts}")
        self.entry.delete(0, tk.END)
        self.entry.focus_set()


if __name__ == "__main__":
    root = tk.Tk()
    game = GuessingGame(root)
    root.mainloop()
