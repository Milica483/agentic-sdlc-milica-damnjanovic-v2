# 1. Introduction and Goals

## 1.1 Purpose

This architecture describes a local Conway's Game of Life application. It
provides a graphical interface for configuring and observing a cellular
automaton while keeping the implementation simple, modular, and testable. The
application is packaged for platform-independent local Docker deployment and
reached through noVNC in a standard web browser.

The architecture follows the accepted decisions in
[ADR-001](09-architecture-decisions.md): Python 3.12, Tkinter, a modular
monolith, an in-memory grid, and pytest.

## 1.2 Requirements Overview

The application shall allow a user to:

- Configure the initial grid state.
- Advance the simulation by one generation.
- Start and pause automatic simulation.
- Reset the grid.
- Observe the current grid and generation count.

The simulation applies Conway's Game of Life rules to each generation:

1. A live cell survives with two or three live neighbours.
2. A dead cell becomes alive with exactly three live neighbours.
3. All other cells die or remain dead.

## 1.3 Quality Goals

The following quality goals guide the architecture, in priority order:

| Priority | Quality goal | Architectural implication |
|---|---|---|
| 1 | Correctness | Keep generation calculation deterministic and independent of Tkinter so it can be covered by unit tests. |
| 2 | Testability | Separate the simulation engine and grid state from user-interface concerns. |
| 3 | Simplicity | Use a modular monolith and in-memory state; avoid an application server, database, or unnecessary frameworks. |
| 4 | Usability | Make generation control, automatic execution, reset, and current-state observation directly available in the UI. |
| 5 | Responsiveness | Use Tkinter's scheduling facilities for automatic advancement without introducing unnecessary concurrency. |

## 1.4 Stakeholders

| Stakeholder | Interest |
|---|---|
| User | Configure, control, and observe the simulation easily. |
| Developer | Maintain a small, cohesive codebase with independently testable modules. |
| Reviewer or learner | Understand how the implementation maps to Conway's Game of Life rules and the kata requirements. |

## 1.5 Scope

### In scope

- A local Docker deployment of the Tkinter desktop application, presented
  through noVNC.
- A fixed-size finite grid held in memory with configurable cell states.
- Manual and automatic generation advancement.
- Reset and generation-count behavior.
- Unit and component tests using pytest.

### Out of scope

- Persistent storage or loading/saving patterns.
- Remote network access, multi-user collaboration, or a server API. The local
  noVNC endpoint is only a browser transport for the desktop UI.
- Authentication and authorization.
- Distributed processing or independently deployable services.
- Advanced visualization beyond the current grid and generation count.
