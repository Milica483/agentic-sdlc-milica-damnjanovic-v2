# 4. Solution Strategy

## 4.1 Architectural Approach

Implement the application as a modular monolith with three cohesive
responsibilities:

1. **User Interface** — Tkinter-based presentation and user interaction.
2. **Simulation Engine** — pure Conway's Game of Life generation logic.
3. **Grid State** — ownership and mutation of the current fixed-size grid,
   initial/reset behavior, and generation count.

The modules run in one Python desktop process and communicate through explicit
method calls and data structures. No application-level network boundary,
database, message broker, or independently deployable service is introduced.
Docker and noVNC wrap the process for local browser-based deployment without
changing these module boundaries.

## 4.2 Core Simulation Strategy

The Simulation Engine calculates a new grid from a snapshot of the current
grid:

1. Read each cell in the fixed-size grid.
2. Count its live neighbors within the grid boundaries.
3. Treat coordinates outside the grid as dead; do not wrap coordinates.
4. Apply Conway's survival and birth rules.
5. Return a new grid without mutating the input grid.

Grid State then replaces the current grid with the returned grid and
increments the generation count. Keeping the calculation separate from state
storage makes the rules deterministic and straightforward to test with
pytest.

## 4.3 User Interaction Strategy

The User Interface presents the grid as editable cells and exposes controls
for:

- Toggling cell states while configuring the initial grid.
- Advancing one generation.
- Starting and pausing automatic simulation.
- Resetting the grid.
- Viewing the current grid and generation count.

The UI delegates simulation and state operations to the internal modules. It
does not implement Conway's rules or own the authoritative grid data.

## 4.4 Automatic Simulation Strategy

Automatic simulation uses Tkinter's scheduling facility, such as `after`, to
schedule the next generation on the UI event loop. The UI retains the
scheduled callback identifier so it can cancel the callback when the user
pauses or resets the simulation.

This approach avoids unnecessary threads and concurrency while preserving a
responsive event-driven desktop application. Each scheduled step performs one
normal state transition and schedules the next step only while automatic
simulation is active.

## 4.5 Reset Strategy

Reset is an explicit state transition coordinated by the User Interface and
Grid State:

1. Cancel any scheduled automatic-simulation callback.
2. Clear every cell in the fixed-size grid.
3. Set the generation count to zero.
4. Refresh the rendered grid and displayed count.

The reset operation leaves the application paused and ready for a new
configuration.

## 4.6 Testing Strategy

Testing is layered with pytest:

- **Simulation Engine tests** verify neighbor counting, births, survival,
  deaths, boundaries, and representative known patterns.
- **Grid State tests** verify configuration, replacement of generations,
  generation counting, and reset behavior.
- **User Interface tests** verify command wiring and observable state changes,
  using focused seams around Tkinter scheduling where a display is not
  required.

The pure Simulation Engine is the primary correctness boundary. Tkinter
integration is tested separately so the rules do not depend on a graphical
environment.
