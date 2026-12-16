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
        current_state = self.grid_state.is_alive(row, col)
        self.grid_state.set_cell(row, col, not current_state)
        self.view.render_cell(row, col, self.grid_state.is_alive(row, col))
        self.view.render_generation(self.grid_state.generation)

    def handle_next_generation(self):
        self.grid_state.advance()
        self.refresh()

    def handle_start(self):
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
        if self.scheduled_callback is not None:
            self.view.after_cancel(self.scheduled_callback)
            self.scheduled_callback = None
        self.is_running = False

    def handle_reset(self):
        if self.scheduled_callback is not None:
            self.view.after_cancel(self.scheduled_callback)
            self.scheduled_callback = None
        self.grid_state.reset()
        self.is_running = False
        self.refresh()
