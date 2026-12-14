from src.grid_state import GridState


def test_grid_be_001_1_s1_accept_valid_cell_update():
    # GIVEN
    grid = GridState(rows=3, cols=3)

    # WHEN
    grid.set_cell(1, 1, True)

    # THEN
    for row in range(3):
        for col in range(3):
            assert grid.is_alive(row, col) == ((row, col) == (1, 1))

    assert grid.generation == 0


def test_grid_be_001_1_s2_reject_invalid_cell_update():
    # GIVEN
    grid = GridState(rows=3, cols=3)
    grid.set_cell(1, 1, True)
    original_cells = [row[:] for row in grid.cells]
    original_generation = grid.generation

    # WHEN
    invalid_updates = [(-1, 0, True), (0, 0, "alive")]

    # THEN
    for row, col, alive in invalid_updates:
        try:
            grid.set_cell(row, col, alive)
        except ValueError as error:
            assert "invalid cell update" in str(error)
        else:
            raise AssertionError("invalid cell update was accepted")

    assert grid.cells == original_cells
    assert grid.generation == original_generation
