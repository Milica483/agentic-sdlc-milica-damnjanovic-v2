from src.simulation_engine import calculate_next_generation


def test_simulation_be_001_1_s1_apply_conways_rules_without_mutating_input():
    # GIVEN
    grid = [[False] * 5 for _ in range(5)]
    grid[2][1:4] = [True, True, True]
    original_grid = [row[:] for row in grid]

    # WHEN
    result = calculate_next_generation(grid)

    # THEN
    expected = [[False] * 5 for _ in range(5)]
    for row in range(1, 4):
        expected[row][2] = True
    assert result == expected
    assert grid == original_grid
