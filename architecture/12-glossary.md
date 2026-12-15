# 12. Glossary

| Term | Definition |
|---|---|
| **Automatic simulation** | Repeated generation advancement initiated by Start and scheduled through Tkinter while active. |
| **Cell** | One position in the finite grid, with a state of alive or dead. |
| **Conway's Game of Life** | A cellular automaton in which each cell's next state is determined by its current state and the number of live neighboring cells. |
| **Generation** | One complete application of Conway's rules to the current grid, producing the next grid. |
| **Generation count** | The number of successful generation advancements since the current grid was configured or reset. |
| **Grid State** | The application component that owns cell states and the generation count, and handles configuration, advancement, and reset. |
| **Fixed-size finite grid** | A bounded rectangular grid with configured dimensions. Positions outside its boundaries are treated as dead; there is no wrapping. |
| **In-memory state** | Runtime data held in the application process and lost when the application closes. |
| **Modular monolith** | A single deployable application organized into cohesive modules with explicit responsibilities and dependencies. |
| **Pause** | A User Interface operation that stops automatic advancement and cancels the scheduled callback while leaving manual advancement available. |
| **Reset** | A User Interface command that stops automatic simulation, clears all cells, and sets the generation count to zero. |
| **Simulation Engine** | The Tkinter-independent component that calculates the next grid from a snapshot using Conway's rules. |
| **Start** | A User Interface operation that activates automatic simulation and schedules a callback; it is a no-op if already active. |
| **Tkinter `after()`** | Tkinter's event-loop scheduling facility used to run a future callback without introducing additional concurrency. |
| **User Interface** | The Tkinter component that renders the grid and count, accepts user commands, and exclusively owns Start, Pause, and automatic scheduling. |
| **Docker deployment** | The local container packaging of the unchanged Python/Tkinter application and its display dependencies. |
| **noVNC** | A browser-based VNC client used as the local access bridge to the containerized Tkinter display. |
