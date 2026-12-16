from src.simulation_engine import calculate_next_generation


class GridState:
    def __init__(self, rows=50, cols=50):
        self._rows = rows
        self._cols = cols
        self.cells = [[False for _ in range(cols)] for _ in range(rows)]
        self.generation = 0

    @property
    def rows(self):
        return self._rows

    @property
    def cols(self):
        return self._cols

    def set_cell(self, row, col, alive):
        if not (isinstance(row, int) and isinstance(col, int)):
            raise ValueError("invalid cell update: coordinates must be integers")
        if not (0 <= row < len(self.cells) and 0 <= col < len(self.cells[0])):
            raise ValueError("invalid cell update: coordinates are out of bounds")
        if not isinstance(alive, bool):
            raise ValueError("invalid cell update: state must be boolean")
        self.cells[row][col] = alive

    def is_alive(self, row, col):
        return self.cells[row][col]

    def get_state(self):
        return [row[:] for row in self.cells], self.generation

    def advance(self):
        self.cells = calculate_next_generation(self.cells)
        self.generation += 1

    def reset(self):
        self.cells = [[False for _ in range(self._cols)] for _ in range(self._rows)]
        self.generation = 0
