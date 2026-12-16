import logging

from src.grid_state import GridState
from src.user_interface import UserInterface
from tests.fakes import RecordingView


def test_grid_story_002_s1_reset_configured_grid_to_empty_paused_state():
    # GIVEN
    grid_state = GridState(rows=2, cols=2)
    grid_state.set_cell(0, 1, True)
    grid_state.set_cell(1, 0, True)
    grid_state.generation = 3
    view = RecordingView()
    user_interface = UserInterface(grid_state, view)

    # WHEN
    user_interface.handle_reset()

    # THEN
    assert grid_state.cells == [[False, False], [False, False]]
    assert grid_state.generation == 0
    assert user_interface.is_running is False
    assert view.rendered_cells == [
        (0, 0, False),
        (0, 1, False),
        (1, 0, False),
        (1, 1, False),
    ]
    assert view.rendered_generations == [0]


def test_grid_story_002_s2_reset_active_simulation_cancels_callback_and_stays_paused():
    # GIVEN
    class SchedulingView(RecordingView):
        def __init__(self):
            super().__init__()
            self.cancelled_callbacks = []

        def after_cancel(self, callback_id):
            self.cancelled_callbacks.append(callback_id)

    grid_state = GridState(rows=2, cols=2)
    grid_state.set_cell(0, 1, True)
    grid_state.generation = 2
    view = SchedulingView()
    user_interface = UserInterface(grid_state, view)
    user_interface.is_running = True
    user_interface.scheduled_callback = "callback-1"

    # WHEN
    user_interface.handle_reset()

    # THEN
    assert view.cancelled_callbacks == ["callback-1"]
    assert user_interface.scheduled_callback is None
    assert user_interface.is_running is False
    assert grid_state.cells == [[False, False], [False, False]]
    assert grid_state.generation == 0


def test_ui_be_002_1_s1_start_schedules_one_callback_without_advancing():
    # GIVEN
    class SchedulingView(RecordingView):
        def __init__(self):
            super().__init__()
            self.scheduled = []

        def after(self, delay, callback):
            self.scheduled.append((delay, callback))
            return "callback-1"

    grid_state = RecordingGridState()
    view = SchedulingView()
    user_interface = UserInterface(grid_state, view)

    # WHEN
    user_interface.handle_start()

    # THEN
    assert len(view.scheduled) == 1
    assert view.scheduled[0][0] == 100
    assert user_interface.scheduled_callback == "callback-1"
    assert user_interface.is_running is True
    assert grid_state.advance_called is False


def test_ui_be_002_1_s2_callback_advances_refreshes_and_reschedules():
    # GIVEN
    class SchedulingView(RecordingView):
        def __init__(self):
            super().__init__()
            self.scheduled = []

        def after(self, delay, callback):
            self.scheduled.append((delay, callback))
            return f"callback-{len(self.scheduled)}"

    grid_state = RecordingGridState()
    grid_state.rows = 1
    grid_state.cols = 1
    view = SchedulingView()
    user_interface = UserInterface(grid_state, view)
    user_interface.handle_start()

    # WHEN
    view.scheduled[0][1]()

    # THEN
    assert grid_state.advance_called is True
    assert view.rendered_cells == [(0, 0, False)]
    assert view.rendered_generations == [0]
    assert len(view.scheduled) == 2
    assert user_interface.scheduled_callback == "callback-2"


def test_ui_story_002_s2_start_again_does_not_schedule_duplicate_callback():
    # GIVEN
    class SchedulingView(RecordingView):
        def __init__(self):
            super().__init__()
            self.scheduled = []

        def after(self, delay, callback):
            self.scheduled.append((delay, callback))
            return "callback-1"

    user_interface = UserInterface(RecordingGridState(), SchedulingView())

    # WHEN
    user_interface.handle_start()
    user_interface.handle_start()

    # THEN
    assert len(user_interface.view.scheduled) == 1
    assert user_interface.is_running is True
    assert user_interface.scheduled_callback == "callback-1"


def test_ui_be_003_1_s1_pause_cancels_callback_and_preserves_state():
    # GIVEN
    class SchedulingView(RecordingView):
        def __init__(self):
            super().__init__()
            self.cancelled_callbacks = []

        def after_cancel(self, callback_id):
            self.cancelled_callbacks.append(callback_id)

    grid_state = GridState(rows=1, cols=1)
    grid_state.set_cell(0, 0, True)
    grid_state.generation = 4
    view = SchedulingView()
    user_interface = UserInterface(grid_state, view)
    user_interface.is_running = True
    user_interface.scheduled_callback = "callback-1"

    # WHEN
    user_interface.handle_pause()

    # THEN
    assert view.cancelled_callbacks == ["callback-1"]
    assert user_interface.scheduled_callback is None
    assert user_interface.is_running is False
    assert grid_state.cells == [[True]]
    assert grid_state.generation == 4


def test_ui_be_003_1_s2_pause_without_callback_is_safe_and_unchanged():
    # GIVEN
    grid_state = GridState(rows=1, cols=1)
    grid_state.set_cell(0, 0, True)
    grid_state.generation = 4
    view = RecordingView()
    user_interface = UserInterface(grid_state, view)

    # WHEN
    user_interface.handle_pause()

    # THEN
    assert user_interface.is_running is False
    assert user_interface.scheduled_callback is None
    assert grid_state.cells == [[True]]
    assert grid_state.generation == 4


def test_ui_story_003_s1_paused_callback_does_not_advance_simulation():
    # GIVEN
    class SchedulingView(RecordingView):
        def __init__(self):
            super().__init__()
            self.scheduled = []
            self.cancelled_callbacks = []

        def after(self, delay, callback):
            self.scheduled.append(callback)
            return "callback-1"

        def after_cancel(self, callback_id):
            self.cancelled_callbacks.append(callback_id)

    grid_state = RecordingGridState()
    grid_state.rows = 1
    grid_state.cols = 1
    view = SchedulingView()
    user_interface = UserInterface(grid_state, view)
    user_interface.handle_start()

    # WHEN
    user_interface.handle_pause()
    view.scheduled[0]()

    # THEN
    assert grid_state.advance_called is False
    assert view.cancelled_callbacks == ["callback-1"]
    assert view.scheduled == [view.scheduled[0]]


def test_simulation_infra_001_3_s2_log_simulation_controls_and_generation_count(
    caplog,
):
    # GIVEN
    caplog.set_level(logging.INFO)
    grid = GridState(rows=2, cols=2)

    class SchedulingView(RecordingView):
        def after(self, _delay, _callback):
            return "callback-1"

        def after_cancel(self, _callback_id):
            pass

    view = SchedulingView()
    interface = UserInterface(grid, view)

    # WHEN
    interface.handle_start()
    interface.handle_pause()
    interface.handle_next_generation()
    interface.handle_reset()

    # THEN
    messages = [record.getMessage() for record in caplog.records]
    assert "simulation started" in messages
    assert "simulation paused" in messages
    assert "simulation advanced to generation 1" in messages
    assert "simulation reset" in messages
    assert grid.generation == 0
    assert interface.is_running is False


def test_simulation_infra_001_3_s3_log_rejected_input_and_unexpected_exception(
    caplog,
):
    # GIVEN
    caplog.set_level(logging.INFO)
    grid = GridState(rows=2, cols=2)
    grid.set_cell(0, 0, True)
    view = RecordingView()
    interface = UserInterface(grid, view)

    def fail_to_advance():
        raise RuntimeError("engine failure")

    grid.advance = fail_to_advance

    # WHEN
    interface.handle_cell_selection(9, 9)
    interface.handle_next_generation()

    # THEN
    messages = [record.getMessage() for record in caplog.records]
    assert any("rejected user input" in message for message in messages)
    assert any("unexpected exception" in message for message in messages)
    assert grid.cells == [[True, False], [False, False]]
    assert grid.generation == 0


def test_simulation_infra_001_3_s4_keep_diagnostics_local_and_non_sensitive(
    caplog,
):
    # GIVEN
    caplog.set_level(logging.INFO)
    grid = GridState(rows=1, cols=1)
    grid.set_cell(0, 0, True)
    interface = UserInterface(grid, RecordingView())

    # WHEN
    interface.handle_next_generation()

    # THEN
    messages = [record.getMessage() for record in caplog.records]
    assert all("[[True]]" not in message for message in messages)
    module_logger = logging.getLogger("src.user_interface")
    assert all(
        not isinstance(handler, logging.FileHandler)
        for handler in module_logger.handlers
    )


def test_ui_story_001_s1_display_initial_dead_grid_and_zero_generation():
    # GIVEN
    grid_state = type(
        "InitialGridState",
        (),
        {
            "rows": 2,
            "cols": 3,
            "generation": 0,
            "is_alive": lambda self, row, col: False,
        },
    )()
    view = RecordingView()

    # WHEN
    user_interface = UserInterface(grid_state, view)
    user_interface.initialize()

    # THEN
    assert view.rendered_cells == [
        (row, col, False) for row in range(2) for col in range(3)
    ]
    assert view.rendered_generations == [0]


def test_ui_fe_001_1_s1_refresh_renders_supplied_grid_and_generation():
    # GIVEN
    class SuppliedGridState:
        rows = 2
        cols = 3
        generation = 7

        def __init__(self):
            self.cells = [[True, False, True], [False, True, False]]
            self.reads = []

        def is_alive(self, row, col):
            self.reads.append((row, col))
            return self.cells[row][col]

    grid_state = SuppliedGridState()
    original_cells = [row[:] for row in grid_state.cells]
    view = RecordingView()
    user_interface = UserInterface(grid_state, view)

    # WHEN
    user_interface.refresh()

    # THEN
    assert view.rendered_cells == [
        (0, 0, True),
        (0, 1, False),
        (0, 2, True),
        (1, 0, False),
        (1, 1, True),
        (1, 2, False),
    ]
    assert view.rendered_generations == [7]
    assert grid_state.cells == original_cells
    assert grid_state.reads == [(row, col) for row in range(2) for col in range(3)]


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


def test_simulation_fe_001_1_s1_advance_once_render_updated_grid_and_remain_paused():
    # GIVEN
    grid_state = RecordingGridState()
    grid_state.rows = 1
    grid_state.cols = 1
    view = RecordingView()
    user_interface = UserInterface(grid_state, view)

    # WHEN
    user_interface.handle_next_generation()

    # THEN
    assert grid_state.advance_called is True
    assert view.rendered_cells == [(0, 0, False)]
    assert view.rendered_generations == [0]
    assert user_interface.is_running is False
