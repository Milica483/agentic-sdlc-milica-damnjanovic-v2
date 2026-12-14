class GridState:
    def __init__(self, rows=50, cols=50):
        self.cells = [[False for _ in range(cols)] for _ in range(rows)]
        self.generation = 0

    def set_cell(self, row, col, alive):
        self.cells[row][col] = alive

    def is_alive(self, row, col):
        return self.cells[row][col]
