from src.grid_state import GridState
from src.tkinter_application import GameOfLifeApplication, TkinterGridView


class FakeRoot:
    pass


class GeometryRoot:
    def geometry(self, value):
        self.geometry_value = value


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


class FakeCanvas:
    instances = []

    def __init__(self, parent, **options):
        self.options = options
        self.bindings = {}
        self.rectangles = []
        FakeCanvas.instances.append(self)

    def grid(self, **options):
        self.grid_options = options

    def bind(self, event, callback):
        self.bindings[event] = callback

    def create_rectangle(self, *coordinates, **options):
        self.rectangles.append((coordinates, options))
        return len(self.rectangles)

    def itemconfigure(self, item, **options):
        self.rectangles[item - 1][1].update(options)


class CanvasTk:
    Canvas = FakeCanvas
    Label = FakeLabel


def test_tkinter_view_uses_one_canvas_for_the_fixed_grid():
    # GIVEN
    FakeCanvas.instances.clear()

    # WHEN
    TkinterGridView(FakeRoot(), 50, 50, lambda row, col: None, tk_module=CanvasTk)

    # THEN
    assert len(FakeCanvas.instances) == 1


def test_tkinter_application_sizes_window_for_grid_and_generation_label():
    # GIVEN
    root = GeometryRoot()
    grid_state = GridState()

    # WHEN
    application = GameOfLifeApplication(root, grid_state=grid_state, tk_module=CanvasTk)

    # THEN
    assert root.geometry_value == "600x630"
    assert application.view.canvas.options["width"] == 600
    assert application.view.canvas.options["height"] == 600


def test_tkinter_application_renders_alive_cell_with_canvas_fill_color():
    # GIVEN
    application = GameOfLifeApplication(
        FakeRoot(), grid_state=GridState(rows=2, cols=2), tk_module=CanvasTk
    )

    # WHEN
    event = type("Event", (), {"x": 18, "y": 18})()
    application.view.canvas.bindings["<Button-1>"](event)

    # THEN
    rectangle_id = application.view._rectangles[(1, 1)]
    assert application.view.canvas.rectangles[rectangle_id - 1][1]["fill"] == "black"


def test_grid_story_001_s1_configure_cell_through_tkinter_ui():
    # GIVEN
    grid_state = GridState(rows=2, cols=2)
    application = GameOfLifeApplication(
        FakeRoot(), grid_state=grid_state, tk_module=CanvasTk
    )

    # WHEN
    application.view.cell_button(1, 1).invoke()

    # THEN
    assert grid_state.is_alive(1, 1) is True
    assert grid_state.generation == 0
    assert application.view.cell_button(1, 1).options["background"] == "black"
    assert application.view.generation_label.options["text"] == "Generation: 0"


def test_grid_story_001_s2_toggle_configured_cell_back_to_dead():
    # GIVEN
    grid_state = GridState(rows=2, cols=2)
    grid_state.set_cell(1, 1, True)
    grid_state.set_cell(0, 0, True)
    application = GameOfLifeApplication(
        FakeRoot(), grid_state=grid_state, tk_module=CanvasTk
    )

    # WHEN
    event = type("Event", (), {"x": 18, "y": 18})()
    application.view.canvas.bindings["<Button-1>"](event)

    # THEN
    assert grid_state.is_alive(1, 1) is False
    assert grid_state.is_alive(0, 0) is True
    assert grid_state.generation == 0
    rectangle_id = application.view._rectangles[(1, 1)]
    assert application.view.canvas.rectangles[rectangle_id - 1][1]["fill"] == "white"
