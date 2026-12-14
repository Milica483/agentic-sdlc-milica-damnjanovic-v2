from src.grid_state import GridState


def test_grid_be_001_1_s1_accept_valid_cell_update():
    # GIVEN
    grid = GridState(rows=3, cols=3)

    # WHEN
    grid.set_cell(1, 1, True)

    # THEN
    assert grid.cells == [
        [False, False, False],
        [False, True, False],
        [False, False, False],
    ]
    assert grid.generation == 0
