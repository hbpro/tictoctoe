"""Board state and win/draw detection."""

WINNING_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # cols
    (0, 4, 8), (2, 4, 6),             # diagonals
]


class Board:
    def __init__(self):
        self.cells = [" "] * 9

    def is_valid_move(self, pos: int) -> bool:
        return 0 <= pos < 9 and self.cells[pos] == " "

    def place(self, pos: int, mark: str) -> None:
        self.cells[pos] = mark

    def is_full(self) -> bool:
        return " " not in self.cells

    def winner(self) -> str | None:
        for a, b, c in WINNING_LINES:
            if self.cells[a] != " " and self.cells[a] == self.cells[b] == self.cells[c]:
                return self.cells[a]
        return None

    def __str__(self) -> str:
        rows = [self.cells[i:i + 3] for i in range(0, 9, 3)]
        return "\n---------\n".join(" | ".join(row) for row in rows)
