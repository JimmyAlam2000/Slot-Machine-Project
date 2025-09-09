import tkinter as tk
from tkinter import messagebox
import random

MAX_LINES = 3
MAX_BET = 100
MIN_BET = 1

ROWS = 3
COLS = 3

symbol_count = {
    "A": 2,
    "B": 4,
    "C": 6,
    "D": 8
}

symbol_value = {
    "A": 5,
    "B": 4,
    "C": 3,
    "D": 2
}


def check_winnings(columns, lines, bet, values):
    winnings = 0
    winning_lines = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            if column[line] != symbol:
                break
        else:
            winnings += values[symbol] * bet
            winning_lines.append(line + 1)
    return winnings, winning_lines


def get_slot_machine_spin(rows, cols, symbols):
    all_symbols = []
    for symbol, count in symbols.items():
        all_symbols.extend([symbol] * count)

    columns = []
    for _ in range(cols):
        current_symbols = all_symbols[:]
        column = []
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)
        columns.append(column)
    return columns


class SlotMachineApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Vice City Slot Machine 🎰")
        self.root.configure(bg="#1a001f")  # Dark purple background
        self.balance = 0

        neon_font = ("Arial", 18, "bold")

        # Balance
        self.balance_label = tk.Label(
            root, text="Balance: $0",
            font=("Arial", 20, "bold"),
            fg="#ff00ff", bg="#1a001f"
        )
        self.balance_label.pack(pady=10)

        # Deposit
        deposit_frame = tk.Frame(root, bg="#1a001f")
        deposit_frame.pack(pady=5)
        tk.Label(deposit_frame, text="Deposit:", font=neon_font,
                 fg="#00ffff", bg="#1a001f").pack(side="left")
        self.deposit_entry = tk.Entry(deposit_frame, width=10,
                                      bg="#330033", fg="#00ffcc",
                                      insertbackground="#00ffff", font=("Arial", 16))
        self.deposit_entry.pack(side="left")
        tk.Button(deposit_frame, text="Add", command=self.deposit,
                  font=neon_font, fg="#ffcc00", bg="#330033",
                  activebackground="#660066", width=6).pack(side="left")

        # Betting options
        options_frame = tk.Frame(root, bg="#1a001f")
        options_frame.pack(pady=5)
        tk.Label(options_frame, text="Lines (1-3):", font=neon_font,
                 fg="#ff66ff", bg="#1a001f").pack(side="left")
        self.lines_entry = tk.Entry(options_frame, width=5,
                                    bg="#330033", fg="#ff99ff",
                                    insertbackground="#ff66ff", font=("Arial", 16))
        self.lines_entry.insert(0, "1")
        self.lines_entry.pack(side="left")

        tk.Label(options_frame, text="Bet per line:", font=neon_font,
                 fg="#66ffff", bg="#1a001f").pack(side="left")
        self.bet_entry = tk.Entry(options_frame, width=5,
                                  bg="#330033", fg="#66ffff",
                                  insertbackground="#66ffff", font=("Arial", 16))
        self.bet_entry.insert(0, "1")
        self.bet_entry.pack(side="left")

        # Slot machine display (BIG numbers now)
        self.slot_labels = [[tk.Label(root, text="?",
                                      font=("Courier", 40, "bold"),  # larger font
                                      fg="#ff33cc", bg="#1a001f",
                                      width=4, relief="groove", bd=3)
                             for _ in range(COLS)] for _ in range(ROWS)]
        for row in self.slot_labels:
            frame = tk.Frame(root, bg="#1a001f")
            frame.pack()
            for lbl in row:
                lbl.pack(side="left", padx=8, pady=8)

        # Spin button
        self.spin_button = tk.Button(root, text="SPIN!", command=self.spin,
                                     font=("Arial", 22, "bold"),
                                     fg="#000", bg="#ff3399",
                                     activebackground="#ff66cc",
                                     width=12, height=2)
        self.spin_button.pack(pady=20)

        # Result message
        self.result_label = tk.Label(root, text="",
                                     font=("Arial", 18, "bold"),
                                     fg="#00ffcc", bg="#1a001f")
        self.result_label.pack(pady=10)

    def deposit(self):
        try:
            amount = int(self.deposit_entry.get())
            if amount > 0:
                self.balance += amount
                self.update_balance()
                self.deposit_entry.delete(0, tk.END)
            else:
                messagebox.showwarning("Invalid", "Deposit must be greater than 0")
        except ValueError:
            messagebox.showwarning("Invalid", "Please enter a number")

    def update_balance(self):
        self.balance_label.config(text=f"Balance: ${self.balance}")

    def spin(self):
        if self.balance <= 0:
            messagebox.showwarning("No Balance", "Deposit money before spinning!")
            return

        try:
            lines = int(self.lines_entry.get())
            bet = int(self.bet_entry.get())
        except ValueError:
            messagebox.showwarning("Invalid", "Enter valid numbers for lines and bet")
            return

        if not (1 <= lines <= MAX_LINES):
            messagebox.showwarning("Invalid", f"Lines must be between 1 and {MAX_LINES}")
            return

        if not (MIN_BET <= bet <= MAX_BET):
            messagebox.showwarning("Invalid", f"Bet must be between {MIN_BET} and {MAX_BET}")
            return

        total_bet = bet * lines
        if total_bet > self.balance:
            messagebox.showwarning("Not enough balance", f"You only have ${self.balance}")
            return

        self.balance -= total_bet
        slots = get_slot_machine_spin(ROWS, COLS, symbol_count)

        # Update slot machine display
        colors = ["#ff33cc", "#33ffff", "#ffff33", "#ff9933"]
        for r in range(ROWS):
            for c in range(COLS):
                color = random.choice(colors)
                self.slot_labels[r][c].config(text=slots[c][r], fg=color)

        winnings, winning_lines = check_winnings(slots, lines, bet, symbol_value)
        self.balance += winnings
        self.update_balance()

        if winnings > 0:
            self.result_label.config(text=f"You won ${winnings} on lines {winning_lines}", fg="#00ff99")
        else:
            self.result_label.config(text="No win, try again!", fg="#ff4444")


if __name__ == "__main__":
    root = tk.Tk()
    app = SlotMachineApp(root)
    root.mainloop()
