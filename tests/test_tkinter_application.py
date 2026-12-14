from src.grid_state import GridState
from src.tkinter_application import GameOfLifeApplication


class FakeRoot:
    pass


class FakeButton:
    def __init__(self, parent, **options):
        self.options = options

    def grid(self, **options):
        self.grid_options = options

    def configure(self, **options):
        self.options.update(options)

    def invoke(self):
        self.options["command"]()


class FakeLabel:
    def __init__(self, parent, **options):
        self.options = options

    def grid(self, **options):
        self.grid_options = options

    def configure(self, **options):
        self.options.update(options)


class FakeTk:
    Button = FakeButton
    Label = FakeLabel


def test_grid_story_001_s1_configure_cell_through_tkinter_ui():
    # GIVEN
    grid_state = GridState(rows=2, cols=2)
    application = GameOfLifeApplication(
        FakeRoot(), grid_state=grid_state, tk_module=FakeTk
    )

    # WHEN
    application.view.cell_button(1, 1).invoke()

    # THEN
    assert grid_state.is_alive(1, 1) is True
    assert grid_state.generation == 0
    assert application.view.cell_button(1, 1).options["background"] == "black"
    assert application.view.generation_label.options["text"] == "Generation: 0"
