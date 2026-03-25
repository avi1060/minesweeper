import tkinter as tk
from tkinter import messagebox, simpledialog
import random
from enum import Enum


class GameStatus(Enum):
    PLAYING = 0
    LOSE = 1
    WIN = 2


class MineBoard:
    def __init__(self, w, h, k):
        self.w = w
        self.h = h
        self.mines = k
        self.board = [[0 for _ in range(w)] for _ in range(h)]
        self.revealed = [[False for _ in range(w)] for _ in range(h)]
        self.allocateMines()

        self.cells_to_open = w * h - k
        self.opened = 0  # SCORE

    def allocateMines(self):
        positions = random.sample(range(self.w * self.h), self.mines)
        for i in positions:
            r, c = i // self.w, i % self.w
            self.board[r][c] = -1

        for r in range(self.h):
            for c in range(self.w):
                if self.board[r][c] == -1:
                    continue
                count = 0
                for dr in range(-1, 2):
                    for dc in range(-1, 2):
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < self.h and 0 <= nc < self.w:
                            if self.board[nr][nc] == -1:
                                count += 1
                self.board[r][c] = count

    def reveal(self, r, c):
        if self.revealed[r][c]:
            return None

        self.revealed[r][c] = True

        if self.board[r][c] != -1:
            self.opened += 1

        return self.board[r][c]


class MinesweeperGUI:
    def __init__(self, root):
        self.root = root
        self.start_game()

    def start_game(self):
        # ASK USER INPUT
        w = simpledialog.askinteger("Input", "Enter number of columns:", minvalue=5, maxvalue=20)
        h = simpledialog.askinteger("Input", "Enter number of rows:", minvalue=5, maxvalue=20)
        m = simpledialog.askinteger("Input", "Enter number of mines:", minvalue=1, maxvalue=(w*h)-1)

        self.game = MineBoard(w, h, m)

        self.frame = tk.Frame(self.root)
        self.frame.pack()

        self.score_label = tk.Label(self.root, text="Score: 0", font=("Arial", 12))
        self.score_label.pack()

        self.buttons = [[None for _ in range(w)] for _ in range(h)]

        for r in range(h):
            for c in range(w):
                btn = tk.Button(self.frame, width=4, height=2,
                                command=lambda r=r, c=c: self.click(r, c))
                btn.grid(row=r, column=c)
                btn.bind("<Button-3>", lambda e, r=r, c=c: self.flag(r, c))
                self.buttons[r][c] = btn

    def update_score(self):
        self.score_label.config(text=f"Score: {self.game.opened}")

    def click(self, r, c):
        value = self.game.reveal(r, c)

        if value is None:
            return

        if value == -1:
            self.buttons[r][c].config(text="💣", bg="red")
            messagebox.showinfo("Game Over", f"💥 You hit a mine!\nScore: {self.game.opened}")
            self.root.destroy()
            return

        self.buttons[r][c].config(text=str(value), state="disabled")
        self.update_score()

        # WIN CONDITION
        if self.game.opened == self.game.cells_to_open:
            messagebox.showinfo("Win", f"🎉 You Win!\nFinal Score: {self.game.opened}")
            self.root.destroy()

    def flag(self, r, c):
        btn = self.buttons[r][c]
        if btn["text"] == "":
            btn.config(text="🚩")
        else:
            btn.config(text="")


# MAIN
root = tk.Tk()
root.title("Minesweeper 💣")

app = MinesweeperGUI(root)

root.mainloop()