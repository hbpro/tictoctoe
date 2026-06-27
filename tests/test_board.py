from tictactoe.board import Board


def test_initial_board_empty():
    board = Board()
    assert board.cells == [" "] * 9
    assert board.winner() is None
    assert not board.is_full()


def test_valid_and_invalid_moves():
    board = Board()
    assert board.is_valid_move(0)
    board.place(0, "X")
    assert not board.is_valid_move(0)
    assert not board.is_valid_move(-1)
    assert not board.is_valid_move(9)


def test_row_win():
    board = Board()
    for pos in (0, 1, 2):
        board.place(pos, "X")
    assert board.winner() == "X"


def test_column_win():
    board = Board()
    for pos in (0, 3, 6):
        board.place(pos, "O")
    assert board.winner() == "O"


def test_diagonal_win():
    board = Board()
    for pos in (0, 4, 8):
        board.place(pos, "X")
    assert board.winner() == "X"


def test_full_board_is_draw():
    board = Board()
    marks = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
    for pos, mark in enumerate(marks):
        board.place(pos, mark)
    assert board.is_full()
    assert board.winner() is None
