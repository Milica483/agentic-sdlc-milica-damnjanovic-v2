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
