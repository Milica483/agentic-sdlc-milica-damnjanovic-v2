# 3. System Scope and Context

## 3.1 System Scope

The system is a local desktop application that simulates Conway's Game of
Life on a fixed-size finite grid. It owns the grid state, applies the
simulation rules, schedules automatic advancement, and presents the current
grid and generation count to the user.

The system does not persist data and does not communicate with external
services. In the local Docker deployment, browser interaction is carried by a
noVNC display bridge; the application interaction remains the Tkinter user
interface.

## 3.2 System Context

### Primary actor

**User** — configures cell states, controls simulation execution, resets the
grid, and observes the current grid and generation count.

### System

**Game of Life** — provides the graphical interface and coordinates the
simulation of generations.

### External systems

There are no external application systems in scope. Docker, the virtual
display, and noVNC are deployment infrastructure on the user's computer, not
business systems or application dependencies.

## 3.3 System Context Diagram

The existing C4 System Context diagram is reused because it accurately
captures the system boundary and the User-to-Game-of-Life interaction.

![C4 System Context](diagrams/c4-context.svg)

Source: [`c4-context.puml`](diagrams/c4-context.puml)

## 3.4 Context Relationships

| From | To | Interaction |
|---|---|---|
| User | Game of Life | Configures the initial state, controls manual or automatic simulation, resets the grid, and observes the grid and generation count. |

The system context intentionally remains simple. Internal responsibilities are
described in the Building Block View rather than being exposed as separate
systems or services at this level.
