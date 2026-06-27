import pytest

from tictactoe.game import Game
from tictactoe.player import Player


def make_game():
    return Game(Player("Alice", "X"), Player("Bob", "O"))


def test_turn_alternates():
    game = make_game()
    assert game.current_player.mark == "X"
    game.play_move(0)
    assert game.current_player.mark == "O"


def test_invalid_move_raises():
    game = make_game()
    game.play_move(0)
    with pytest.raises(ValueError):
        game.play_move(0)


def test_winner_result():
    game = make_game()
    for pos in (0, 3, 1, 4, 2):  # X: 0,1,2 ; O: 3,4
        game.play_move(pos)
    assert game.is_over()
    assert game.result() == "Alice wins!"


def test_draw_result():
    game = make_game()
    for pos in (0, 1, 2, 4, 3, 5, 7, 6, 8):
        game.play_move(pos)
    assert game.is_over()
    assert game.result() == "It's a draw!"
