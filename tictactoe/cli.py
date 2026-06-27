"""Command-line interface for Tic Tac Toe."""
from tictactoe.game import Game
from tictactoe.player import Player


def get_move(game: Game) -> int:
    while True:
        raw = input(f"{game.current_player.name} ({game.current_player.mark}), enter cell (1-9): ")
        if raw.isdigit() and game.board.is_valid_move(int(raw) - 1):
            return int(raw) - 1
        print("Invalid move, try again.")


def main() -> None:
    game = Game(Player("Player 1", "X"), Player("Player 2", "O"))
    print(game.board)
    while not game.is_over():
        pos = get_move(game)
        game.play_move(pos)
        print(game.board)
    print(game.result())


if __name__ == "__main__":
    main()
