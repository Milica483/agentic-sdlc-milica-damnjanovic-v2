def calculate_next_generation(grid):
    rows = len(grid)
    cols = len(grid[0])
    result = [[False] * cols for _ in range(rows)]

    for row in range(rows):
        for col in range(cols):
            neighbors = sum(
                grid[neighbor_row][neighbor_col]
                for neighbor_row in range(max(0, row - 1), min(rows, row + 2))
                for neighbor_col in range(max(0, col - 1), min(cols, col + 2))
                if (neighbor_row, neighbor_col) != (row, col)
            )
            result[row][col] = neighbors == 3 or (grid[row][col] and neighbors == 2)

    return result
