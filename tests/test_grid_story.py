from src.grid_state import GridState
from src.user_interface import UserInterface


class RecordingView:
    def __init__(self):
        self.rendered_cells = []
        self.rendered_generations = []

    def render_cell(self, row, col, alive):
        self.rendered_cells.append((row, col, alive))

    def render_generation(self, generation):
        self.rendered_generations.append(generation)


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
