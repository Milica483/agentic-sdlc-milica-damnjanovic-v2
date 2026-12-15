from src.grid_state import GridState


def test_grid_infra_001_1_s1_configure_cells_without_external_storage():
    # GIVEN
    grid_state = GridState(rows=3, cols=3)

    # WHEN
    grid_state.set_cell(1, 1, True)

    # THEN
    assert grid_state.is_alive(1, 1) is True
    assert grid_state.generation == 0
