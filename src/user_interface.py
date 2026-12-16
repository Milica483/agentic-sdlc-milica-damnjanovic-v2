import logging

logger = logging.getLogger(__name__)


class UserInterface:
    def __init__(self, grid_state, view):
        self.grid_state = grid_state
        self.view = view
        self.is_running = False
        self.scheduled_callback = None

    def initialize(self):
        self.refresh()

    def refresh(self):
        for row in range(self.grid_state.rows):
            for col in range(self.grid_state.cols):
                self.view.render_cell(row, col, self.grid_state.is_alive(row, col))
        self.view.render_generation(self.grid_state.generation)

    def handle_cell_selection(self, row, col):
        try:
            current_state = self.grid_state.is_alive(row, col)
            self.grid_state.set_cell(row, col, not current_state)
            self.view.render_cell(row, col, self.grid_state.is_alive(row, col))
            self.view.render_generation(self.grid_state.generation)
        except (IndexError, TypeError, ValueError) as error:
            logger.warning("rejected user input: %s", error)

    def handle_next_generation(self):
        try:
            self.grid_state.advance()
        except Exception:
            logger.exception("unexpected exception while advancing simulation")
            return
        logger.info("simulation advanced to generation %s", self.grid_state.generation)
        self.refresh()

    def handle_start(self):
        logger.info("simulation started")
        if self.is_running:
            return
        self.is_running = True
        self.scheduled_callback = self.view.after(100, self._run_automatic_step)

    def _run_automatic_step(self):
        if not self.is_running:
            return
        self.handle_next_generation()
        self.scheduled_callback = self.view.after(100, self._run_automatic_step)

    def handle_pause(self):
        logger.info("simulation paused")
        if self.scheduled_callback is not None:
            self.view.after_cancel(self.scheduled_callback)
            self.scheduled_callback = None
        self.is_running = False

    def handle_reset(self):
        logger.info("simulation reset")
        if self.scheduled_callback is not None:
            self.view.after_cancel(self.scheduled_callback)
            self.scheduled_callback = None
        self.grid_state.reset()
        self.is_running = False
        self.refresh()
