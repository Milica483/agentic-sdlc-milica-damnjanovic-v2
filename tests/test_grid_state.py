import pytest

from src.grid_state import GridState


def test_grid_be_002_1_s1_clear_all_state_without_engine_call(monkeypatch):
    # GIVEN
    grid = GridState(rows=2, cols=3)
    grid.set_cell(0, 1, True)
    grid.set_cell(1, 2, True)
    grid.generation = 5

    def fail_if_called(_cells):
        raise AssertionError("reset must not invoke the Simulation Engine")

    monkeypatch.setattr("src.grid_state.calculate_next_generation", fail_if_called)

    # WHEN
    grid.reset()

    # THEN
    assert grid.cells == [[False, False, False], [False, False, False]]
    assert grid.generation == 0


def test_grid_be_002_1_s2_reset_empty_state_is_safe_and_unchanged():
    # GIVEN
    grid = GridState(rows=2, cols=2)
    original_cells = [row[:] for row in grid.cells]
    original_generation = grid.generation

    # WHEN
    grid.reset()

    # THEN
    assert grid.cells == original_cells
    assert grid.generation == original_generation


def test_ui_be_001_1_s1_read_current_state_without_mutation_or_engine_call(
    monkeypatch,
):
    # GIVEN
    grid = GridState(rows=2, cols=2)
    grid.set_cell(0, 1, True)
    grid.generation = 4
    original_cells = [row[:] for row in grid.cells]
    original_generation = grid.generation

    def fail_if_called(_cells):
        raise AssertionError("reading state must not invoke the Simulation Engine")

    monkeypatch.setattr("src.grid_state.calculate_next_generation", fail_if_called)

    # WHEN
    cells, generation = grid.get_state()

    # THEN
    assert cells == original_cells
    assert generation == original_generation
    assert grid.cells == original_cells
    assert grid.generation == original_generation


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
    original_cells = [[grid.is_alive(row, col) for col in range(3)] for row in range(3)]
    original_generation = grid.generation

    # WHEN
    invalid_updates = [(-1, 0, True), (3, 0, True), (0, 0, "alive")]

    # THEN
    for row, col, alive in invalid_updates:
        with pytest.raises(ValueError, match="invalid cell update"):
            grid.set_cell(row, col, alive)

        assert [
            [grid.is_alive(row, col) for col in range(3)] for row in range(3)
        ] == original_cells
        assert grid.generation == original_generation


def test_grid_story_001_s1_expose_fixed_grid_dimensions():
    # GIVEN
    grid = GridState(rows=3, cols=4)

    # WHEN
    rows = grid.rows
    cols = grid.cols

    # THEN
    assert rows == 3
    assert cols == 4


def test_simulation_be_001_2_s1_replace_grid_and_increment_generation():
    # GIVEN
    grid = GridState(rows=5, cols=5)
    grid.cells[2][1:4] = [True, True, True]

    # WHEN
    grid.advance()

    # THEN
    expected = [[False] * 5 for _ in range(5)]
    for row in range(1, 4):
        expected[row][2] = True
    assert grid.cells == expected
    assert grid.generation == 1
