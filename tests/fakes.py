class RecordingView:
    def __init__(self):
        self.rendered_cells = []
        self.rendered_generations = []

    def render_cell(self, row, col, alive):
        self.rendered_cells.append((row, col, alive))

    def render_generation(self, generation):
        self.rendered_generations.append(generation)
