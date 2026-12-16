# 8. Cross-cutting Concepts

## 8.1 User Interaction and Authorization

The application is a local single-user desktop application. It has no
accounts, authentication, authorization, or application network API. The user
who starts the local Docker deployment can configure and control the simulation
through the locally published noVNC browser endpoint.

The User Interface is the sole entry point for user actions. It validates
basic interaction inputs, such as grid coordinates and control state, before
delegating to Grid State.

## 8.2 State Ownership and Consistency

Grid State is the single owner of the current fixed-size grid and generation
count. Other components access state through explicit operations rather than
maintaining competing copies of mutable application state.

The Simulation Engine receives a grid snapshot and returns a new grid. It does
not mutate Grid State directly. This makes generation transitions atomic from
the perspective of the UI: the displayed grid and generation count are
refreshed after Grid State completes the transition.

## 8.3 Error Handling

- Invalid cell coordinates or unsupported cell values are rejected at the
  Grid State boundary.
- Commands that are invalid for the current UI state are handled safely. For
  example, starting an already active simulation is a no-op.
- Pausing an inactive simulation and resetting an already empty grid are
  idempotent operations.
- Unexpected UI or runtime errors should be surfaced without silently
  corrupting the in-memory grid.
- The application should preserve a usable UI state after recoverable input
  errors and provide a clear user-facing message where appropriate.

The Simulation Engine should use explicit, predictable inputs and avoid
recovering from malformed internal state by silently changing it.

## 8.4 Logging and Diagnostics

The initial application does not require persistent or remote logging. If
diagnostic logging is added, it should use Python's standard `logging`
facility and remain local to the process.

Useful diagnostic events include:

- Application startup and shutdown.
- Start, pause, and reset commands.
- Generation advancement and generation count.
- Rejected user input and unexpected exceptions.

Grid contents should not be logged by default because they are user state and
are not needed for normal operation.

## 8.5 Scheduling and Lifecycle

Automatic simulation scheduling is owned exclusively by the User Interface and
uses Tkinter's `after()` facility. The UI must retain the scheduled callback
identifier so it can cancel the callback on pause, reset, and application
shutdown.

Starting while active must not schedule a second callback. This invariant
prevents duplicate generation advancement and keeps lifecycle behavior
deterministic without introducing concurrency.

## 8.6 Configuration

The default grid size is 50x50 cells.

Grid dimensions and the automatic-advance interval are
application configuration values. They should be defined
in one place rather than scattered throughout the modules.

The current grid contents remain runtime state and are
not persisted.


## 8.7 Testing and Determinism

- Simulation Engine behavior is tested as pure logic with pytest.
- Grid State tests verify ownership, transitions, reset, and generation count.
- User Interface tests verify command wiring and scheduling behavior.
- Tests must cover the no-duplicate-callback invariant and cancellation on
  pause and reset.
- Tests should avoid reliance on wall-clock timing where possible by
  controlling or faking the Tkinter scheduling boundary.

## 8.8 Local Docker and Browser Access

- Docker packages the unchanged Python/Tkinter modular monolith together with
  the desktop display and noVNC bridge needed for local browser access.
- The noVNC endpoint is published only on the local host by default; it is not
  an authentication or multi-user boundary.
- Container startup and shutdown must start and stop the single application
  process and its display bridge together.
- The deployment must not persist or replicate the in-memory grid state.
