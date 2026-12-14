class UserInterface:
    def __init__(self, grid_state, view):
        self.grid_state = grid_state
        self.view = view

    def handle_cell_selection(self, row, col):
        current_state = self.grid_state.is_alive(row, col)
        self.grid_state.set_cell(row, col, not current_state)
        self.view.render_cell(row, col, self.grid_state.is_alive(row, col))
        self.view.render_generation(self.grid_state.generation)
