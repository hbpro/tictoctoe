# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Install in editable mode (registers `tictactoe` / `tictactoe-gui` entry points)
pip install -e .

# Run the CLI
python -m tictactoe.cli

# Run the Tkinter GUI
python -m tictactoe.gui

# Run all tests
pytest

# Run a single test file or test
pytest tests/test_board.py
pytest tests/test_game.py::test_winner_result
```

## Architecture

Core game logic is decoupled from any interface, so both `cli.py` and `gui.py` drive the same `Game`/`Board`/`Player` classes without duplicating rules:

- `tictactoe/board.py` — `Board` holds the 9-cell state as a flat list and is the sole place win/draw detection (`WINNING_LINES`) and move validation live.
- `tictactoe/player.py` — `Player` is a plain dataclass (`name`, `mark`); no behavior.
- `tictactoe/game.py` — `Game` owns a `Board` and two `Player`s, tracks whose turn it is, and exposes `play_move`, `is_over`, and `result`. This is the only class either interface talks to.
- `tictactoe/cli.py` — text-based interface; loops on `input()`, calling into `Game`.
- `tictactoe/gui.py` — Tkinter interface; a 3x3 grid of buttons bound to `Game`, no extra dependencies beyond stdlib.

When adding a new interface (e.g. a web UI), follow the same pattern: build it against `Game`'s public methods only, never reach into `Board` internals directly.

The README.md contains a Mermaid UML class diagram reflecting these relationships — keep it in sync when the class structure changes.
