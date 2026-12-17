from src.grid_state import GridState


def test_grid_infra_002_1_s1_reset_in_process_memory_without_external_storage():
    # GIVEN
    grid_state = GridState(rows=2, cols=2)
    grid_state.set_cell(1, 1, True)
    grid_state.generation = 4

    # WHEN
    grid_state.reset()

    # THEN
    assert grid_state.cells == [[False, False], [False, False]]
    assert grid_state.generation == 0
    assert grid_state.rows == 2
    assert grid_state.cols == 2


def test_grid_infra_001_1_s1_configure_cells_without_external_storage():
    # GIVEN
    grid_state = GridState(rows=3, cols=3)

    # WHEN
    grid_state.set_cell(1, 1, True)

    # THEN
    assert grid_state.is_alive(1, 1) is True
    assert grid_state.generation == 0
