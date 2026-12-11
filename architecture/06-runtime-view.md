# 6. Runtime View

## 6.1 Runtime Interaction Model

The application is event-driven. User actions enter through the Tkinter User
Interface. The User Interface exclusively handles start, pause, and scheduling
of automatic simulation. Grid State handles cell configuration, generation
advancement, and reset. The Simulation Engine calculates a next-generation
grid without owning UI or scheduling concerns.

Every generation advancement, whether manual or automatic, follows the same
path:

1. The User Interface requests advancement from Grid State.
2. Grid State captures the current grid.
3. Grid State asks the Simulation Engine to calculate the next grid.
4. Grid State replaces the current grid and increments the generation count.
5. The User Interface renders the updated grid and count.

## 6.2 Configure Cells and Reset

Cell configuration updates Grid State through the User Interface. Reset is
coordinated by the User Interface: it cancels any scheduled callback, then
asks Grid State to clear all cells and reset the generation count to zero.

![Configure and reset sequence](diagrams/sequence-configure-reset.svg)

Source: [`sequence-configure-reset.puml`](diagrams/sequence-configure-reset.puml)

## 6.3 Manual Generation Advancement

Manual advancement uses the same domain path as automatic advancement and
does not start or alter automatic scheduling.

![Manual advance sequence](diagrams/sequence-manual-advance.svg)

Source: [`sequence-manual-advance.puml`](diagrams/sequence-manual-advance.puml)

## 6.4 Automatic Simulation

Start and pause are exclusively User Interface operations. The User Interface
uses Tkinter's `after()` scheduling facility and cancels the active callback
when paused. No additional thread or concurrency mechanism is introduced.

![Automatic simulation sequence](diagrams/sequence-automatic-simulation.svg)

Source: [`sequence-automatic-simulation.puml`](diagrams/sequence-automatic-simulation.puml)

## 6.5 Runtime Invariants

- A scheduled callback advances the simulation only while automatic simulation
  is active.
- Pressing Start while automatic simulation is already active is a no-op; the
  User Interface does not schedule an additional callback.
- Pause and reset cancel the active scheduled callback.
- Grid State is the sole owner of the current grid and generation count.
- The Simulation Engine does not mutate the input grid.
- A generation count increases exactly once for each successful advancement.
