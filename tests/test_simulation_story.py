from src.grid_state import GridState


def test_simulation_story_001_s1_advance_oscillating_pattern_one_generation():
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
