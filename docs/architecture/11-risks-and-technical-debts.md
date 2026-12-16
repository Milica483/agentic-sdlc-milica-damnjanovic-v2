# 11. Risks and Technical Debts

## 11.1 Risks

| ID | Risk | Impact | Mitigation |
|---|---|---|---|
| R-1 | Generation calculation exceeds the 100 ms target on a 50x50 grid. | Automatic simulation may feel slow and delay UI events. | Benchmark representative grids with pytest or a focused performance test; optimize neighbor counting only if the target is missed. |
| R-2 | A scheduled callback is duplicated or not cancelled. | Generations may advance multiple times per interval or continue after Pause/Reset. | Keep scheduling exclusively in the User Interface, make Start idempotent, retain the callback identifier, and test Start, Pause, and Reset transitions. |
| R-3 | Boundary handling is implemented as wrapping or with an off-by-one error. | Patterns evolve incorrectly at grid edges. | Keep boundary behavior explicit, treat outside cells as dead, and test edge and corner cases. |
| R-4 | UI code becomes responsible for simulation rules. | Rule changes become difficult to test and maintain. | Keep Conway's rules in the Tkinter-independent Simulation Engine and verify the dependency direction. |
| R-5 | Large configured grids consume excessive memory or event-loop time. | The local application may become unresponsive. | Keep the grid fixed-size, measure representative sizes, and document supported practical limits if needed. |
| R-6 | In-memory state is lost unexpectedly when the process closes. | A user cannot recover a previous simulation. | Treat loss on application close as an explicit scope constraint; consider persistence only as a future requirement. |
| R-7 | The Docker display bridge or noVNC endpoint fails to start. | The application process may be running but inaccessible through the browser. | Treat the display bridge and noVNC as one deployment unit; verify startup health and document local diagnostics. |
| R-8 | The noVNC endpoint is published beyond the local host. | An out-of-scope remote user could access the single-user UI. | Bind the endpoint to the local host by default and do not treat noVNC as an authentication boundary. |

## 11.2 Actual Technical Debt

No actual technical debt is recorded at the current baseline. The architecture
has deliberate simplifications, but they satisfy the approved scope rather
than representing known defects or deferred remediation.

If implementation measurement shows that generation calculation misses the
100 ms target for a 50x50 grid, that performance gap becomes technical debt
and should be recorded with a concrete optimization plan.

Testing through a controlled Tkinter scheduling boundary is an intentional
deterministic testing strategy, not technical debt.

## 11.3 Intentional Scope Limitations

The following are explicitly out of scope and should not be treated as debt:

- No persistence or pattern import/export; state is intentionally in memory
  only.
- No network access, accounts, authentication, or multi-user collaboration.
- A fixed-size finite grid is used instead of an unbounded or wrapping grid.
- No remote or distributed deployment; Docker and noVNC are limited to the
  local deployment boundary.
- Basic recoverable input feedback is sufficient for the initial interaction
  model.

## 11.4 Potential Future Improvements

These are possible future enhancements, not current debt:

- Save, restore, import, or export patterns.
- Configurable grid dimensions and simulation interval through a richer
  configuration experience.
- Performance optimization or a sparse-grid representation for substantially
  larger grids.
- More advanced visualization, pattern libraries, or user-facing diagnostics.

Each potential improvement requires a new requirement and an assessment
against the accepted simple modular-monolith architecture.

## 11.5 Risk Review

Risks should be reviewed when grid dimensions, scheduling behavior, or
interaction requirements change. Technical debt must not be repaid by
introducing distributed services or unnecessary concurrency without revisiting
the accepted architectural decisions.
