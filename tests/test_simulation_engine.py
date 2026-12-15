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


def test_simulation_be_001_1_s2_treat_boundary_neighbors_as_dead_without_wrapping():
    # GIVEN
    grid = [[False] * 50 for _ in range(50)]
    for row, col in ((0, 0), (0, 49), (49, 0)):
        grid[row][col] = True

    # WHEN
    result = calculate_next_generation(grid)

    # THEN
    assert not any(any(row) for row in result)
