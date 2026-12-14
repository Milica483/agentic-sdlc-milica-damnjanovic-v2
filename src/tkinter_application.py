from src.grid_state import GridState
from src.user_interface import UserInterface


class TkinterGridView:
    def __init__(self, parent, rows, cols, on_cell_selected, tk_module=None):
        if tk_module is None:
            import tkinter as tk

            tk_module = tk

        self._buttons = {}
        for row in range(rows):
            for col in range(cols):
                button = tk_module.Button(
                    parent,
                    width=2,
                    height=1,
                    background="white",
                    command=lambda row=row, col=col: on_cell_selected(row, col),
                )
                button.grid(row=row, column=col)
                self._buttons[(row, col)] = button

        self.generation_label = tk_module.Label(parent, text="Generation: 0")
        self.generation_label.grid(row=rows, column=0, columnspan=cols)

    def cell_button(self, row, col):
        return self._buttons[(row, col)]

    def render_cell(self, row, col, alive):
        self._buttons[(row, col)].configure(background="black" if alive else "white")

    def render_generation(self, generation):
        self.generation_label.configure(text=f"Generation: {generation}")


class GameOfLifeApplication:
    def __init__(self, root, grid_state=None, tk_module=None):
        self.grid_state = grid_state or GridState()
        self.view = TkinterGridView(
            root,
            len(self.grid_state.cells),
            len(self.grid_state.cells[0]),
            self._handle_cell_selection,
            tk_module=tk_module,
        )
        self.user_interface = UserInterface(self.grid_state, self.view)

    def _handle_cell_selection(self, row, col):
        self.user_interface.handle_cell_selection(row, col)
