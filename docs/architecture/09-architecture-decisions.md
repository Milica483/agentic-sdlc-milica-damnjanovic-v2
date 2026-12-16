# 9. Architecture Decisions

## ADR-001: Technology Stack and Architecture

**Status:** Accepted

**Context:**

Game of Life requires a simulation engine, grid state
management and a graphical user interface.

**Decision:**

- Language: Python 3.12
- GUI framework: Tkinter
- Architecture: Modular monolith
- Data storage: In-memory grid
- Testing: pytest

**Rationale:**

- Python enables simple implementation of simulation rules.
- Tkinter is sufficient for the required graphical interface.
- A modular monolith is sufficient given the complexity of the problem.
- No persistent storage is required.

**Consequences:**

- The application runs locally without an application server; the local Docker
  deployment may include a noVNC display bridge for browser access.
- Simulation state is lost when the application closes.
- Large grids may require performance optimization.

## ADR-002: Separate UI, Grid State, and Simulation Engine

**Status:** Accepted

**Context:**

The application must provide a graphical interface, maintain mutable
simulation state, and calculate Conway's Game of Life rules. Combining these
responsibilities would make the rules difficult to test and would allow UI
concerns to leak into the domain logic.

**Decision:**

Use three cohesive modules within the modular monolith:

- User Interface: presentation, user commands, and automatic-simulation
  scheduling.
- Grid State: cell configuration, generation advancement, reset, and
  generation count ownership.
- Simulation Engine: pure calculation of the next grid from a snapshot.

**Rationale:**

This gives the simulation rules a deterministic boundary that can be tested
without Tkinter, while keeping the solution small and avoiding service
boundaries that are not justified by the kata.

**Consequences:**

- The modules have clear responsibilities and low coupling.
- The Simulation Engine cannot directly update application state.
- The User Interface must coordinate commands and rendering through Grid State.
- Additional abstractions should be introduced only when a concrete
  requirement justifies them.

## ADR-003: Use Tkinter Scheduling Without Additional Concurrency

**Status:** Accepted

**Context:**

The application must support automatic simulation while remaining a simple
local desktop application. Introducing threads or background workers would
add lifecycle and synchronization complexity for a requirement that can be
handled by the Tkinter event loop.

**Decision:**

The User Interface exclusively owns start, pause, and automatic scheduling.
Use Tkinter's `after()` facility to schedule callbacks. Retain the callback
identifier, make Start idempotent while active, and cancel the callback on
Pause, Reset, and application shutdown.

**Rationale:**

Tkinter already provides event-loop scheduling, which is sufficient for this
simulation and avoids unnecessary concurrency. Explicit callback ownership
also prevents duplicate advancement loops.

**Consequences:**

- The application remains single-process and single-threaded.
- Start while active is a no-op rather than creating another callback.
- Pause and reset must reliably cancel scheduled callbacks.
- A very large or slow generation calculation could affect UI responsiveness.

## ADR-004: Use a Fixed-Size Non-Wrapping Grid

**Status:** Accepted

**Context:**

The application needs a finite, configurable play area. Conway's rules need a
defined behavior for cells at the boundary, and the course requirements do
not require an infinite or toroidal grid.

**Decision:**

Represent the simulation as a fixed-size finite grid with default
dimensions of 50x50 cells. Cell states are
configurable as alive or dead. Coordinates outside the grid are treated as
dead; the grid does not wrap around.


**Rationale:**

This is the simplest behavior that satisfies the requirements and makes
boundary behavior explicit and deterministic.

**Consequences:**

- Boundary behavior is straightforward to test.
- Patterns reaching an edge cannot influence cells on the opposite edge.
- Grid dimensions must be selected or configured before the simulation runs.
- Supporting wrapping or an unbounded grid later would require a new decision
  and changes to the Simulation Engine.

## ADR-005: Use Local Docker and noVNC for Platform-Independent Deployment

**Status:** Accepted

**Context:**

The approved application is a Tkinter desktop process, but host-specific GUI
integration makes local setup differ across operating systems. The deployment
needs a consistent local workflow without changing the application modules or
introducing a remote service.

**Decision:**

Package the unchanged Python 3.12 Tkinter modular monolith in a local Docker
container with a virtual display and noVNC/websockify bridge. Publish the
noVNC endpoint on the local host so the user operates the application from a
standard web browser. Keep the deployment single-user and local by default.

**Rationale:**

Docker provides a consistent runtime and dependency boundary across supported
host platforms. noVNC provides browser access to the desktop UI without
requiring host-specific display integration. Both remain deployment concerns,
so the User Interface, Grid State, and Simulation Engine stay in one process
with their existing responsibilities.

**Consequences:**

- Local setup becomes consistent and does not require a host GUI bridge.
- The deployment gains Docker, virtual-display, and noVNC startup dependencies.
- The browser endpoint must remain bound to local access unless a future
  security decision explicitly expands the scope.
- Grid state remains in memory and is lost when the container stops.
