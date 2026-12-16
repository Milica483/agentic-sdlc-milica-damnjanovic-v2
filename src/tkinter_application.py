import logging

from src.grid_state import GridState
from src.user_interface import UserInterface

logger = logging.getLogger(__name__)


class _CellHandle:
    def __init__(self, view, row, col):
        self._view = view
        self._row = row
        self._col = col

    @property
    def options(self):
        return {"background": self._view.cell_color(self._row, self._col)}

    def invoke(self):
        self._view._on_cell_selected(self._row, self._col)


class TkinterGridView:
    def __init__(
        self,
        parent,
        rows,
        cols,
        on_cell_selected,
        tk_module=None,
        cell_size=12,
        on_next_generation=None,
        on_reset=None,
        on_start=None,
        on_pause=None,
    ):
        if tk_module is None:
            import tkinter as tk

            tk_module = tk

        self._on_cell_selected = on_cell_selected
        self._parent = parent
        self._cell_size = cell_size
        self._canvas_dimensions = (cols * cell_size, rows * cell_size)
        self._rectangles = {}
        self.canvas = tk_module.Canvas(
            parent,
            width=self._canvas_dimensions[0],
            height=self._canvas_dimensions[1],
            background="white",
            highlightthickness=0,
        )
        self.canvas.grid(row=0, column=0)
        self.canvas.bind("<Button-1>", self._handle_canvas_click)
        if hasattr(parent, "grid_columnconfigure"):
            parent.grid_columnconfigure(0, weight=1)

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

        self.control_bar = tk_module.Frame(parent)
        self.control_bar.grid(row=1, column=0, sticky="")
        self.generation_label = tk_module.Label(self.control_bar, text="Generation: 0")
        self.generation_label.pack(side="left", padx=8)
        self.next_generation_button = tk_module.Button(
            self.control_bar, text="Next Generation", command=on_next_generation
        )
        self.next_generation_button.pack(side="left", padx=8)
        self.reset_button = tk_module.Button(
            self.control_bar, text="Reset", command=on_reset
        )
        self.reset_button.pack(side="left", padx=8)
        self.start_button = tk_module.Button(
            self.control_bar, text="Start", command=on_start
        )
        self.start_button.pack(side="left", padx=8)
        self.pause_button = tk_module.Button(
            self.control_bar, text="Pause", command=on_pause
        )
        self.pause_button.pack(side="left", padx=8)

    def cell_button(self, row, col):
        return _CellHandle(self, row, col)

    @property
    def canvas_dimensions(self):
        return self._canvas_dimensions

    def cell_color(self, row, col):
        return self.canvas.itemcget(self._rectangles[(row, col)], "fill")

    def render_cell(self, row, col, alive):
        color = "black" if alive else "white"
        self.canvas.itemconfigure(self._rectangles[(row, col)], fill=color)

    def render_generation(self, generation):
        self.generation_label.configure(text=f"Generation: {generation}")

    def after_cancel(self, callback_id):
        self._parent.after_cancel(callback_id)

    def after(self, delay, callback):
        return self._parent.after(delay, callback)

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
            on_next_generation=self._handle_next_generation,
            on_reset=self._handle_reset,
            on_start=self._handle_start,
            on_pause=self._handle_pause,
        )
        if hasattr(root, "geometry"):
            root.geometry(
                f"{max(800, self.grid_state.cols * self.view._cell_size)}x"
                f"{self.grid_state.rows * self.view._cell_size + 80}"
            )
        self.user_interface = UserInterface(self.grid_state, self.view)
        self.user_interface.initialize()

    def _handle_cell_selection(self, row, col):
        self.user_interface.handle_cell_selection(row, col)

    def _handle_next_generation(self):
        self.user_interface.handle_next_generation()

    def _handle_reset(self):
        self.user_interface.handle_reset()

    def _handle_start(self):
        self.user_interface.handle_start()

    def _handle_pause(self):
        self.user_interface.handle_pause()


def main(tk_module=None):
    logging.basicConfig(level=logging.INFO)
    if tk_module is None:
        import tkinter as tk

        tk_module = tk

    root = tk_module.Tk()
    application = GameOfLifeApplication(root, tk_module=tk_module)
    logger.info("application started")
    try:
        root.mainloop()
    finally:
        logger.info("application shut down")
    return application


if __name__ == "__main__":
    main()
