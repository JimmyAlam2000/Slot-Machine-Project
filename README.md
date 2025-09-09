🎰 Slot Machine Game

This project contains two versions of a slot machine game:

Console Version – simple text-based slot machine (original).

GUI Version – styled PyQt5 retro slot machine with 80s Miami/Vice City colors.

🔧 Requirements

Python 3.8+

Install dependencies (for GUI only):

pip install PyQt5

▶️ How to Run
1. Console Version

File: slot_machine_console.py

Run with:

python slot_machine_console.py


Deposit an amount.

Choose number of lines to bet on (1–3).

Choose your bet per line.

Spin to see if you win!

2. GUI Version

File: slot_machine_gui.py

Run with:

python slot_machine_gui.py


Enter deposit at the start.

Set number of lines and bet using spin boxes.

Press Spin 🎲 to play.

Retro neon colors + enlarged numbers/dialogs for readability.

📂 Project Structure
/slot_machine_project
│
├── slot_machine_console.py   # Original console version (untouched)
├── slot_machine_gui.py       # PyQt5 GUI version (retro styled)
└── README.md                 # This file

🎨 Notes

The GUI uses PyQt5; if you prefer PySide6, just swap imports.

Both versions use the same game rules: 3x3 grid, 4 symbols with different probabilities & payouts.

You can adjust symbol counts/values in the code if you want a custom balance.
