"""Game loop orchestrating board and players."""
from tictactoe.board import Board
from tictactoe.player import Player


class Game:
    def __init__(self, player1: Player, player2: Player):
        self.board = Board()
        self.players = [player1, player2]
        self.turn = 0

    @property
    def current_player(self) -> Player:
        return self.players[self.turn % 2]

    def play_move(self, pos: int) -> None:
        if not self.board.is_valid_move(pos):
            raise ValueError(f"Invalid move: {pos}")
        self.board.place(pos, self.current_player.mark)
        self.turn += 1

    def is_over(self) -> bool:
        return self.board.winner() is not None or self.board.is_full()

    def result(self) -> str:
        winner_mark = self.board.winner()
        if winner_mark:
            winner = next(p for p in self.players if p.mark == winner_mark)
            return f"{winner.name} wins!"
        return "It's a draw!"
