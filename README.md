# Tic Tac Toe

A simple, modular command-line Tic Tac Toe game written in Python.

## Project Structure

```
tictoctoe/
├── tictactoe/
│   ├── __init__.py
│   ├── board.py      # Board state, move validation, win/draw detection
│   ├── player.py      # Player data model
│   ├── game.py         # Game loop orchestration
│   ├── cli.py          # Command-line interface / entry point
│   └── gui.py          # Tkinter graphical interface / entry point
├── tests/
│   ├── test_board.py
│   └── test_game.py
├── pyproject.toml
└── README.md
```

## Running

**Command line:**

```bash
python -m tictactoe.cli
```

Enter a number 1-9 corresponding to the board cell when prompted.

**Graphical (Tkinter):**

```bash
python -m tictactoe.gui
```

Click a cell to make a move.

Or, after installing the package (`pip install -e .`), use the `tictactoe` / `tictactoe-gui` entry points.

## Testing

```bash
pip install pytest
pytest
```

## UML Class Diagram

```mermaid
classDiagram
    class Board {
        -cells: list[str]
        +is_valid_move(pos: int) bool
        +place(pos: int, mark: str) None
        +is_full() bool
        +winner() str | None
    }

    class Player {
        +name: str
        +mark: str
    }

    class Game {
        -board: Board
        -players: list[Player]
        -turn: int
        +current_player: Player
        +play_move(pos: int) None
        +is_over() bool
        +result() str
    }

    class CLI {
        +get_move(game: Game) int
        +main() None
    }

    class TicTacToeGUI {
        -game: Game
        -buttons: list
        +on_click(pos: int) None
    }

    Game --> Board : owns
    Game --> Player : has 2
    CLI --> Game : drives
    TicTacToeGUI --> Game : drives
```
