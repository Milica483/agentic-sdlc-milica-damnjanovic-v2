import logging
import runpy
import sys
from pathlib import Path

from src.grid_state import GridState
from src.tkinter_application import GameOfLifeApplication, TkinterGridView, main


def test_grid_story_002_s1_virtual_display_provides_space_below_grid():
    # GIVEN
    start_local_path = Path("/usr/local/bin/start-local.sh")
    if not start_local_path.exists():
        start_local_path = Path("scripts/start-local.sh")
    start_local = start_local_path.read_text()

    # WHEN
    display_configuration = next(
        line for line in start_local.splitlines() if line.startswith("Xvfb")
    )

    # THEN
    assert "800x700x24" in display_configuration


def test_grid_story_002_s1_size_window_and_place_controls_horizontally_below_grid():
    # GIVEN
    root = GeometryRoot()
    application = GameOfLifeApplication(
        root, grid_state=GridState(rows=50, cols=50), tk_module=CanvasTk
    )

    # WHEN
    controls = (
        application.view.generation_label,
        application.view.next_generation_button,
        application.view.reset_button,
    )

    # THEN
    assert root.geometry_value == "800x680"
    assert application.view.control_bar.grid_options == {
        "row": 1,
        "column": 0,
        "sticky": "",
    }
    assert [control.pack_options["side"] for control in controls] == [
        "left",
        "left",
        "left",
    ]
    assert all(control.pack_options["padx"] == 8 for control in controls)


def test_ui_fe_002_1_s1_start_control_activates_automatic_simulation():
    # GIVEN
    class SchedulingRoot(GeometryRoot):
        def __init__(self):
            self.scheduled = []

        def after(self, delay, callback):
            self.scheduled.append((delay, callback))
            return "callback-1"

    root = SchedulingRoot()
    application = GameOfLifeApplication(
        root, grid_state=GridState(rows=1, cols=1), tk_module=CanvasTk
    )

    # WHEN
    application.view.start_button.invoke()

    # THEN
    assert application.view.start_button.options["text"] == "Start"
    assert application.user_interface.is_running is True
    assert application.user_interface.scheduled_callback == "callback-1"
    assert len(root.scheduled) == 1


def test_ui_fe_003_1_s1_pause_control_cancels_active_automatic_simulation():
    # GIVEN
    class SchedulingRoot(GeometryRoot):
        def __init__(self):
            self.scheduled = []
            self.cancelled = []

        def after(self, delay, callback):
            self.scheduled.append((delay, callback))
            return "callback-1"

        def after_cancel(self, callback_id):
            self.cancelled.append(callback_id)

    root = SchedulingRoot()
    application = GameOfLifeApplication(
        root, grid_state=GridState(rows=1, cols=1), tk_module=CanvasTk
    )
    application.view.start_button.invoke()

    # WHEN
    application.view.pause_button.invoke()

    # THEN
    assert application.view.pause_button.options["text"] == "Pause"
    assert root.cancelled == ["callback-1"]
    assert application.user_interface.is_running is False
    assert application.user_interface.scheduled_callback is None


def test_simulation_infra_001_3_s1_log_application_startup_and_shutdown(
    caplog, monkeypatch
):
    # GIVEN
    caplog.set_level(logging.INFO)
    LaunchTk.window = None
    basic_config_calls = []
    monkeypatch.setattr(
        logging,
        "basicConfig",
        lambda **kwargs: basic_config_calls.append(kwargs),
    )

    # WHEN
    main(tk_module=LaunchTk)

    # THEN
    assert basic_config_calls == [{"level": logging.INFO}]
    messages = [record.getMessage() for record in caplog.records]
    assert "application started" in messages
    assert "application shut down" in messages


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

    def pack(self, **options):
        self.pack_options = options

    def configure(self, **options):
        self.options.update(options)

    def invoke(self):
        self.options["command"]()


class FakeLabel:
    def __init__(self, parent, **options):
        self.options = options

    def grid(self, **options):
        self.grid_options = options

    def pack(self, **options):
        self.pack_options = options

    def configure(self, **options):
        self.options.update(options)


class FakeTk:
    Button = FakeButton
    Label = FakeLabel

    class Frame:
        def __init__(self, parent, **options):
            self.options = options

        def grid(self, **options):
            self.grid_options = options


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

    def itemcget(self, item, option):
        return self.rectangles[item - 1][1][option]


class CountingCanvas(FakeCanvas):
    def __init__(self, parent, **options):
        super().__init__(parent, **options)
        CanvasTk.created_canvases += 1


class CanvasTk:
    created_canvases = 0
    Canvas = CountingCanvas
    Button = FakeButton
    Label = FakeLabel
    Frame = FakeTk.Frame


class FakeWindow(FakeRoot):
    def __init__(self):
        self.mainloop_called = False

    def geometry(self, value):
        self.geometry_value = value

    def mainloop(self):
        self.mainloop_called = True


class LaunchTk(CanvasTk):
    window = None

    class Tk(FakeWindow):
        def __init__(self):
            super().__init__()
            LaunchTk.window = self


def test_grid_story_001_s1_use_one_canvas_for_fixed_grid():
    # GIVEN
    CanvasTk.created_canvases = 0

    # WHEN
    TkinterGridView(FakeRoot(), 50, 50, lambda row, col: None, tk_module=CanvasTk)

    # THEN
    assert CanvasTk.created_canvases == 1


def test_ui_infra_001_1_s1_render_in_single_local_application_process():
    # GIVEN
    grid_state = GridState(rows=2, cols=2)

    # WHEN
    application = GameOfLifeApplication(
        FakeRoot(), grid_state=grid_state, tk_module=CanvasTk
    )

    # THEN
    assert application.user_interface.grid_state is grid_state
    assert application.user_interface.view is application.view
    assert application.view.generation_label.options["text"] == "Generation: 0"


def test_grid_fe_002_1_s1_reset_control_clears_grid_and_renders_zero():
    # GIVEN
    grid_state = GridState(rows=2, cols=2)
    grid_state.set_cell(0, 1, True)
    grid_state.generation = 2
    application = GameOfLifeApplication(
        FakeRoot(), grid_state=grid_state, tk_module=CanvasTk
    )

    # WHEN
    application.view.reset_button.invoke()

    # THEN
    assert grid_state.cells == [[False, False], [False, False]]
    assert grid_state.generation == 0
    assert application.view.cell_color(0, 1) == "white"
    assert application.view.generation_label.options["text"] == "Generation: 0"


def test_grid_story_001_s1_start_local_tkinter_application():
    # GIVEN
    LaunchTk.window = None

    # WHEN
    application = main(tk_module=LaunchTk)

    # THEN
    assert application.grid_state.rows == 50
    assert LaunchTk.window.mainloop_called is True


def test_grid_story_001_s1_module_entry_point_starts_application(monkeypatch):
    # GIVEN
    LaunchTk.window = None
    monkeypatch.setitem(sys.modules, "tkinter", LaunchTk)

    # WHEN
    runpy.run_module("src.tkinter_application", run_name="__main__")

    # THEN
    assert LaunchTk.window is not None
    assert LaunchTk.window.mainloop_called is True


def test_grid_story_001_s1_size_window_for_grid_and_generation_label():
    # GIVEN
    root = GeometryRoot()
    grid_state = GridState()

    # WHEN
    application = GameOfLifeApplication(root, grid_state=grid_state, tk_module=CanvasTk)

    # THEN
    assert root.geometry_value == "800x680"
    assert application.view.canvas_dimensions == (600, 600)


def test_grid_story_001_s1_render_alive_cell_with_canvas_fill_color():
    # GIVEN
    application = GameOfLifeApplication(
        FakeRoot(), grid_state=GridState(rows=2, cols=2), tk_module=CanvasTk
    )

    # WHEN
    event = type("Event", (), {"x": 18, "y": 18})()
    application.view.canvas.bindings["<Button-1>"](event)

    # THEN
    assert application.view.cell_color(1, 1) == "black"


def test_grid_story_001_s1_cell_color_reads_canvas_fill():
    # GIVEN
    application = GameOfLifeApplication(
        FakeRoot(), grid_state=GridState(rows=2, cols=2), tk_module=CanvasTk
    )
    observed = []

    def itemcget(item, option):
        observed.append((item, option))
        return "canvas-fill"

    application.view.canvas.itemcget = itemcget

    # WHEN
    color = application.view.cell_color(1, 1)

    # THEN
    assert color == "canvas-fill"
    assert observed[0][1] == "fill"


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
    assert application.view.cell_color(1, 1) == "white"
