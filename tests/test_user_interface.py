from src.user_interface import UserInterface


class RecordingGridState:
    def __init__(self):
        self._alive = False
        self.generation = 0
        self.updates = []
        self.advance_called = False

    def is_alive(self, row, col):
        return self._alive

    def set_cell(self, row, col, alive):
        self.updates.append((row, col, alive))
        self._alive = alive

    def advance(self):
        self.advance_called = True


class RecordingView:
    def __init__(self):
        self.rendered_cells = []
        self.rendered_generations = []

    def render_cell(self, row, col, alive):
        self.rendered_cells.append((row, col, alive))

    def render_generation(self, generation):
        self.rendered_generations.append(generation)


def test_grid_fe_001_1_s1_delegate_cell_selection_and_render_state():
    # GIVEN
    grid_state = RecordingGridState()
    view = RecordingView()
    user_interface = UserInterface(grid_state, view)

    # WHEN
    user_interface.handle_cell_selection(1, 2)

    # THEN
    assert grid_state.updates == [(1, 2, True)]
    assert view.rendered_cells == [(1, 2, True)]
    assert view.rendered_generations == [0]
    assert grid_state.generation == 0
    assert grid_state.advance_called is False
