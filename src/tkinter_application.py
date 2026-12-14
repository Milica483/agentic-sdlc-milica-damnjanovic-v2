from src.grid_state import GridState
from src.user_interface import UserInterface


class _CellHandle:
    def __init__(self, view, row, col):
        self._view = view
        self._row = row
        self._col = col

    @property
    def options(self):
        return {"background": self._view._cell_colors[(self._row, self._col)]}

    def invoke(self):
        self._view._on_cell_selected(self._row, self._col)


class TkinterGridView:
    def __init__(
        self, parent, rows, cols, on_cell_selected, tk_module=None, cell_size=12
    ):
        if tk_module is None:
            import tkinter as tk

            tk_module = tk

        self._on_cell_selected = on_cell_selected
        self._cell_size = cell_size
        self._cell_colors = {
            (row, col): "white" for row in range(rows) for col in range(cols)
        }
        self._rectangles = {}
        self.canvas = tk_module.Canvas(
            parent,
            width=cols * cell_size,
            height=rows * cell_size,
            background="white",
            highlightthickness=0,
        )
        self.canvas.grid(row=0, column=0)
        self.canvas.bind("<Button-1>", self._handle_canvas_click)

        for row in range(rows):
            for col in range(cols):
                x0 = col * cell_size
                y0 = row * cell_size
                self._rectangles[(row, col)] = self.canvas.create_rectangle(
                    x0,
                    y0,
                    x0 + cell_size,
                    y0 + cell_size,
                    fill="white",
                    outline="#cccccc",
                )

        self.generation_label = tk_module.Label(parent, text="Generation: 0")
        self.generation_label.grid(row=1, column=0)

    def cell_button(self, row, col):
        return _CellHandle(self, row, col)

    def render_cell(self, row, col, alive):
        color = "black" if alive else "white"
        self._cell_colors[(row, col)] = color
        self.canvas.itemconfigure(self._rectangles[(row, col)], fill=color)

    def render_generation(self, generation):
        self.generation_label.configure(text=f"Generation: {generation}")

    def _handle_canvas_click(self, event):
        col = int(event.x // self._cell_size)
        row = int(event.y // self._cell_size)
        if (row, col) in self._rectangles:
            self._on_cell_selected(row, col)


class GameOfLifeApplication:
    def __init__(self, root, grid_state=None, tk_module=None):
        self.grid_state = grid_state or GridState()
        self.view = TkinterGridView(
            root,
            self.grid_state.rows,
            self.grid_state.cols,
            self._handle_cell_selection,
            tk_module=tk_module,
        )
        if hasattr(root, "geometry"):
            root.geometry(
                f"{self.grid_state.cols * self.view._cell_size}x"
                f"{self.grid_state.rows * self.view._cell_size + 30}"
            )
        self.user_interface = UserInterface(self.grid_state, self.view)

    def _handle_cell_selection(self, row, col):
        self.user_interface.handle_cell_selection(row, col)
