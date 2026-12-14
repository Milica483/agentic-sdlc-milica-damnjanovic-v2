from src.grid_state import GridState
from src.user_interface import UserInterface
from tests.fakes import RecordingView


def test_grid_story_001_s1_configure_cell_as_alive():
    # GIVEN
    grid_state = GridState(rows=3, cols=3)
    view = RecordingView()
    user_interface = UserInterface(grid_state, view)

    # WHEN
    user_interface.handle_cell_selection(1, 1)

    # THEN
    assert grid_state.is_alive(1, 1) is True
    assert grid_state.generation == 0
    assert view.rendered_cells == [(1, 1, True)]
    assert view.rendered_generations == [0]
