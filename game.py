import random as r
import tkinter as tk
from tkinter import messagebox
import time

# --- Original Data ---
l = [["1","2","3"],["4","5","6"],["7","8","9"]]
pos_list = []
current_turn = 1  # 1 = player1, 2 = player2

# --- GUI Setup ---
root = tk.Tk()
root.title("Tic Tac Toe")

info_label = tk.Label(root, text="WELCOME TO TIC TAC TOE GAME", font=("Arial", 14))
info_label.grid(row=0, column=0, columnspan=3, pady=10)

turn_label = tk.Label(root, text="Player 1 Turn", font=("Arial", 12))
turn_label.grid(row=1, column=0, columnspan=3)

# --- Toss Logic (Same idea, GUI adapted) ---
toss = r.choice(["HEADS", "TAILS"])
messagebox.showinfo("Toss", f"Toss Result: {toss}\nWinner starts first")

# --- Game Logic (UNCHANGED CORE CHECKS) ---
def check_winner(val, out, ins, player):
    # Row check
    if all(l[out][i] == val for i in range(3)):
        messagebox.showinfo("Winner", f"Player {player} won")
        root.quit()

    # Column check
    if all(l[i][ins] == val for i in range(3)):
        messagebox.showinfo("Winner", f"Player {player} won")
        root.quit()

    # Diagonal check
    if (l[0][0] == val and l[1][1] == val and l[2][2] == val) or \
       (l[0][2] == val and l[1][1] == val and l[2][0] == val):
        messagebox.showinfo("Winner", f"Player {player} won")
        root.quit()

# --- Button Click Logic ---
def tic_tac_toe_gui(pos, btn):
    global current_turn

    if pos in pos_list:
        messagebox.showerror("Error", "DONT OVERWRITE THE POSITIONS")
        return

    val = "X" if current_turn == 1 else "O"

    # Find position in matrix (same logic)
    for i in range(3):
        for j in range(3):
            if l[i][j] == str(pos):
                l[i][j] = val
                out, ins = i, j

    btn.config(text=val, state="disabled", font=("Arial", 20))
    pos_list.append(pos)

    # Winner check (same logic)
    check_winner(val, out, ins, current_turn)

    # Tie check
    if len(pos_list) == 9:
        messagebox.showinfo("Result", "THE GAME WAS A TIE")
        root.quit()

    # Switch turn
    current_turn = 2 if current_turn == 1 else 1
    turn_label.config(text=f"Player {current_turn} Turn")

# --- Board Buttons ---
buttons = []
pos = 1
for i in range(3):
    for j in range(3):
        btn = tk.Button(root, text=str(pos), width=8, height=4,
                        command=lambda p=pos, b=None: None)
        buttons.append(btn)
        pos += 1

# Assign commands after creation (to preserve logic)
pos = 1
idx = 0
for i in range(3):
    for j in range(3):
        buttons[idx].config(command=lambda p=pos, b=buttons[idx]: tic_tac_toe_gui(p, b))
        buttons[idx].grid(row=i+2, column=j, padx=5, pady=5)
        pos += 1
        idx += 1

root.mainloop()