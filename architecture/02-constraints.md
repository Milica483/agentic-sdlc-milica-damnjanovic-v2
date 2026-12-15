# 2. Architecture Constraints

## 2.1 Accepted Architectural Decisions

The solution must follow the accepted decisions in
[ADR-001](09-architecture-decisions.md):

- Python 3.12.
- Tkinter for the graphical user interface.
- Modular monolith architecture.
- In-memory grid state.
- pytest for testing.

These decisions are accepted and are not revisited by this architecture.

## 2.2 Functional Constraints

- The simulation operates on a fixed-size finite grid
  with default dimensions of 50x50 cells.
- Each cell has a configurable state: alive or dead.
- Cells outside the grid are treated as dead; the grid does not wrap around
  at its boundaries.
- A generation is calculated from the complete current grid and replaces it
  with the next grid state.
- The generation count starts at zero for the configured or reset state and
  increases by one per successful advancement.
- Reset clears the grid, stops automatic simulation, and resets the generation
  count to zero.
- Automatic simulation must be pausable and must not continue scheduling
  advances after it is paused or reset.

## 2.3 Technical Constraints

- The application runs locally in a Docker container. Docker is the deployment
  and packaging boundary; it does not change the application's modular-monolith
  architecture or its Python/Tkinter technology decisions.
- The container exposes the desktop UI locally through noVNC. The user
  interacts with the Tkinter application from a standard web browser connected
  to the locally published noVNC endpoint.
- The deployment must be usable on supported host platforms through a
  platform-independent Docker workflow. Host-specific GUI integration is not a
  deployment prerequisite.
- Grid state is held in memory and is lost when the application closes.
- Tkinter owns the UI event loop. Automatic advancement uses Tkinter's
  scheduling facilities, such as `after`, rather than introducing threads or
  other unnecessary concurrency.
- The simulation engine must not depend on Tkinter so that Conway's rules can
  be tested with pytest independently of the UI.
- The modular boundaries must remain within one deployable application.

## 2.4 Scope Constraints

The architecture does not include:

- Persistent storage or pattern files.
- Remote APIs, authentication, or multi-user access. noVNC is restricted to
  local access and is only a browser transport for the local desktop UI.
- Distributed or independently deployable components.
- A requirement to support an unbounded grid.

## 2.5 Development Constraints

- The implementation should favor small, cohesive modules and explicit
  dependencies between the User Interface, Simulation Engine, and Grid State.
- Tests should cover the rules, state transitions, controls, and generation
  count without requiring a running graphical session where avoidable.
- Changes must preserve the simple architecture and avoid technologies that do
  not directly support the stated requirements. Docker and noVNC are deployment
  concerns only and must not introduce application-level service boundaries.
