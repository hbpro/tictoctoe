"""Tkinter graphical interface for Tic Tac Toe."""
import tkinter as tk
from tkinter import messagebox

from tictactoe.game import Game
from tictactoe.player import Player


class TicTacToeGUI:
    def __init__(self, root: tk.Tk):
        self.game = Game(Player("Player 1", "X"), Player("Player 2", "O"))
        self.root = root
        self.root.title("Tic Tac Toe")
        self.buttons = []

        for pos in range(9):
            btn = tk.Button(
                root,
                text=" ",
                font=("Helvetica", 24),
                width=3,
                height=1,
                command=lambda p=pos: self.on_click(p),
            )
            btn.grid(row=pos // 3, column=pos % 3)
            self.buttons.append(btn)

    def on_click(self, pos: int) -> None:
        if self.game.is_over() or not self.game.board.is_valid_move(pos):
            return
        self.game.play_move(pos)
        self.buttons[pos].config(text=self.game.board.cells[pos])
        if self.game.is_over():
            messagebox.showinfo("Game Over", self.game.result())


def main() -> None:
    root = tk.Tk()
    TicTacToeGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
