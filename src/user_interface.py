class UserInterface:
    def __init__(self, grid_state, view):
        self.grid_state = grid_state
        self.view = view
        self.is_running = False

    def initialize(self):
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
        for row in range(self.grid_state.rows):
            for col in range(self.grid_state.cols):
                self.view.render_cell(row, col, self.grid_state.is_alive(row, col))
        self.view.render_generation(self.grid_state.generation)
