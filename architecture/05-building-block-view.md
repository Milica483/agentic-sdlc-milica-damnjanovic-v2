# 5. Building Block View

## 5.1 Level 1: System

At the system level, the Game of Life is a single local desktop application.
The User interacts with its Tkinter UI through the local Docker/noVNC
deployment path to configure, control, and observe the simulation. There are no
external application systems or application-level runtime services.

The system context is shown in
[Chapter 3](03-system-scope-and-context.md#33-system-context-diagram).

## 5.2 Level 2: Containers

The modular-monolith constraint results in one deployable application
container:

| Container | Technology | Responsibility |
|---|---|---|
| Game of Life Desktop Application | Python 3.12, Tkinter | Hosts the UI, simulation engine, grid state, and Tkinter event-loop scheduling in one local process. |

The in-memory grid is not modeled as a separate container because it is
application state owned by the Grid State component. There is no database or
other external data store.

![C4 Container Diagram](diagrams/c4-container.svg)

Source: [`c4-container.puml`](diagrams/c4-container.puml)

## 5.3 Level 3: Components

The desktop application is divided into three cohesive components:

| Component | Responsibility | Key constraint |
|---|---|---|
| User Interface | Renders the grid and generation count; accepts cell configuration and simulation commands; schedules automatic advancement with Tkinter `after()`. | Must not implement Conway's rules. |
| Grid State | Owns the fixed-size in-memory grid and generation count; handles configuration, replacement of generations, and reset. | Cells outside the grid are dead and the grid never wraps. |
| Simulation Engine | Calculates the next grid from a snapshot using Conway's rules. | Must remain independent of Tkinter and avoid mutating the input grid. |

![C4 Component Diagram](diagrams/c4-component-app.svg)

Source: [`c4-component-app.puml`](diagrams/c4-component-app.puml)

## 5.4 Component Interfaces and Dependencies

- The **User Interface** exclusively owns start, pause, and automatic
  scheduling. It sends cell-configuration, generation-advance, and reset
  commands to **Grid State**, and reads the state needed for rendering.
- **Grid State** handles cell configuration, generation advancement, and reset;
  it does not start, pause, or schedule simulation.
- **Grid State** supplies the current grid to the **Simulation Engine** when an
  advance is requested and stores the returned next generation.
- The **Simulation Engine** has no dependency on Tkinter, timers, or display
  concerns.
- Automatic simulation is an orchestration concern exclusively of the **User
  Interface**. Tkinter schedules the next command while automatic simulation
  is active; the actual state transition still follows the same Grid State and
  Simulation Engine path as manual advancement.

## 5.5 Building Block Principles

- Keep each component cohesive and expose only the operations needed by its
  collaborators.
- Keep the direction of dependencies toward domain behavior rather than UI
  details.
- Pass grid data explicitly at the simulation boundary to preserve
  deterministic calculations and testability.
- Avoid introducing additional modules, services, or concurrency until a
  demonstrated requirement justifies them.
