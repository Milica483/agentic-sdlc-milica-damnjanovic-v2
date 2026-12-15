# User Interface

## UI-STORY-001: Observe the Current Grid and Generation Count

**Priority:** Supporting

**Architecture References:**
- [Chapter 1.2 — Requirements Overview](../../architecture/01-introduction-and-goals.md#12-requirements-overview)
- [Chapter 4.3 — User Interaction Strategy](../../architecture/04-solution-strategy.md#43-user-interaction-strategy)
- [Chapter 5.3 — Components](../../architecture/05-building-block-view.md#53-level-3-components)
- [Chapter 6.1 — Runtime Interaction Model](../../architecture/06-runtime-view.md#61-runtime-interaction-model)

**AS A** user
**I WANT** to see the current grid and generation count
**SO THAT** I can understand the simulation's current state.

### Acceptance Scenarios

### SCENARIO 1: Display the initial state

**Scenario ID**: UI-STORY-001-S1

**GIVEN**
* The application has started with the default fixed-size grid.
* The grid is empty.
* The generation count is zero.

**WHEN**
* The UI finishes initializing.

**THEN**
* The UI displays the complete grid with every cell visibly dead.
* The UI displays generation count zero.

### UI-FE-001.1: Render Current Grid State

**Parent:** UI-STORY-001

**Architecture References:**
- [Chapter 4.3 — User Interaction Strategy](../../architecture/04-solution-strategy.md#43-user-interaction-strategy)
- [Chapter 5.4 — Component Interfaces and Dependencies](../../architecture/05-building-block-view.md#54-component-interfaces-and-dependencies)
- [Chapter 6.1 — Runtime Interaction Model](../../architecture/06-runtime-view.md#61-runtime-interaction-model)

**AS A** user
**I WANT** the UI to render the state supplied by Grid State
**SO THAT** the displayed grid and count represent the authoritative application state.

### Acceptance Scenarios

### SCENARIO 1: Refresh after a state update

**Scenario ID**: UI-FE-001.1-S1

**GIVEN**
* Grid State supplies a fixed-size grid and generation count.

**WHEN**
* The UI refreshes its presentation.

**THEN**
* Every cell is rendered according to its supplied alive or dead state.
* The supplied generation count is displayed.
* The UI does not calculate or mutate the simulation state.

### UI-BE-001.1: Expose Authoritative State for Rendering

**Parent:** UI-STORY-001

**Architecture References:**
- [Chapter 5.3 — Components](../../architecture/05-building-block-view.md#53-level-3-components)
- [Chapter 5.4 — Component Interfaces and Dependencies](../../architecture/05-building-block-view.md#54-component-interfaces-and-dependencies)
- [Chapter 8.2 — State Ownership and Consistency](../../architecture/08-cross-cutting-concepts.md#82-state-ownership-and-consistency)

**AS A** developer
**I WANT** the UI to read the current grid and generation count from Grid State
**SO THAT** rendering uses one authoritative state source.

### Acceptance Scenarios

### SCENARIO 1: Read current state without mutation

**Scenario ID**: UI-BE-001.1-S1

**GIVEN**
* Grid State owns a valid grid and generation count.

**WHEN**
* The UI requests the current state for rendering.

**THEN**
* Grid State returns the current grid and generation count.
* The request does not change either value.
* The Simulation Engine is not invoked.

### UI-INFRA-001.1: Reuse Shared Desktop Runtime

**Parent:** UI-STORY-001

**Architecture References:**
- [Chapter 7.1 — Deployment Overview](../../architecture/07-deployment-view.md#71-deployment-overview)
- [Chapter 7.2 — Deployment Nodes](../../architecture/07-deployment-view.md#72-deployment-nodes)
- [Chapter 7.3 — Runtime and Scheduling](../../architecture/07-deployment-view.md#73-runtime-and-scheduling)
- [Chapter 9 — ADR-005](../../architecture/09-architecture-decisions.md#adr-005-use-local-docker-and-novnc-for-platform-independent-deployment)

The local Python 3.12 and Tkinter runtime requirements are already covered by
the preserved shared infrastructure story
[`SIMULATION-INFRA-001.1`](simulation.md#simulation-infra-0011-execution-environment).
Its Docker image build, dependency installation, containerized test execution,
and pytest project-structure requirements are reused from the same shared
infrastructure story.
Local diagnostic logging is likewise covered by the shared infrastructure story
[`SIMULATION-INFRA-001.3`](simulation.md#simulation-infra-0013-local-logging-and-diagnostics).
No separate UI deployment, server, database, or runtime infrastructure is
introduced.

### Acceptance Scenarios

### SCENARIO 1: Run rendering in the local application

**Scenario ID**: UI-INFRA-001.1-S1

**GIVEN**
* The shared Python and Tkinter runtime is available.

**WHEN**
* The UI renders the current state.

**THEN**
* Rendering occurs in the single local desktop process.
* No external service is required.

## UI-STORY-002: Start Automatic Simulation

**Priority:** Supporting

**Architecture References:**
- [Chapter 4.4 — Automatic Simulation Strategy](../../architecture/04-solution-strategy.md#44-automatic-simulation-strategy)
- [Chapter 5.4 — Component Interfaces and Dependencies](../../architecture/05-building-block-view.md#54-component-interfaces-and-dependencies)
- [Chapter 6.4 — Automatic Simulation](../../architecture/06-runtime-view.md#64-automatic-simulation)
- [Chapter 7.3 — Runtime and Scheduling](../../architecture/07-deployment-view.md#73-runtime-and-scheduling)

**AS A** user
**I WANT** to start automatic simulation
**SO THAT** generations advance repeatedly without requiring a manual action for each one.

### Acceptance Scenarios

### SCENARIO 1: Start automatic advancement

**Scenario ID**: UI-STORY-002-S1

**GIVEN**
* The application is running.
* Automatic simulation is paused.
* The grid is configured or empty.

**WHEN**
* The user selects Start.

**THEN**
* Automatic simulation becomes active.
* The UI schedules automatic advancement through Tkinter `after()`.
* Each scheduled step follows the normal Grid State and Simulation Engine path.
* The displayed grid updates after each automatic step.
* The generation count increases by one per step.

### SCENARIO 2: Do not schedule a duplicate callback

**Scenario ID**: UI-STORY-002-S2

**GIVEN**
* Automatic simulation is already active.
* One scheduled callback is retained by the UI.

**WHEN**
* The user selects Start again.

**THEN**
* The operation is a no-op.
* No additional callback is scheduled.
* The existing automatic simulation remains active.

### UI-FE-002.1: Start Control

**Parent:** UI-STORY-002

**Architecture References:**
- [Chapter 4.4 — Automatic Simulation Strategy](../../architecture/04-solution-strategy.md#44-automatic-simulation-strategy)
- [Chapter 6.4 — Automatic Simulation](../../architecture/06-runtime-view.md#64-automatic-simulation)

**AS A** user
**I WANT** a Start control for automatic simulation
**SO THAT** I can begin repeated generation advancement.

### Acceptance Scenarios

### SCENARIO 1: Activate automatic simulation

**Scenario ID**: UI-FE-002.1-S1

**GIVEN**
* Automatic simulation is paused.

**WHEN**
* The user activates Start.

**THEN**
* The UI marks automatic simulation as active.
* The UI retains the callback identifier returned by Tkinter scheduling.
* The UI does not create a second callback for the same activation.

### UI-BE-002.1: Coordinate Automatic Scheduling

**Parent:** UI-STORY-002

**Architecture References:**
- [Chapter 5.4 — Component Interfaces and Dependencies](../../architecture/05-building-block-view.md#54-component-interfaces-and-dependencies)
- [Chapter 6.4 — Automatic Simulation](../../architecture/06-runtime-view.md#64-automatic-simulation)
- [Chapter 8.5 — Scheduling and Lifecycle](../../architecture/08-cross-cutting-concepts.md#85-scheduling-and-lifecycle)

**AS A** developer
**I WANT** the UI to own automatic scheduling and delegate each step
**SO THAT** automatic execution remains deterministic and uses the same state transition as manual advancement.

### Acceptance Scenarios

### SCENARIO 1: Schedule one active callback

**Scenario ID**: UI-BE-002.1-S1

**GIVEN**
* Automatic simulation is paused.
* No automatic callback is active.

**WHEN**
* The UI handles Start.

**THEN**
* The UI schedules exactly one callback with Tkinter `after()`.
* The callback is stored by the UI.
* The Simulation Engine is not called until the callback executes.

### SCENARIO 2: Keep scheduling while active

**Scenario ID**: UI-BE-002.1-S2

**GIVEN**
* Automatic simulation is active.
* The UI's scheduled callback executes.

**WHEN**
* The callback performs one automatic step.

**THEN**
* The UI requests one normal advancement from Grid State.
* The UI renders the resulting state through the existing UI rendering path.
* The UI schedules the next callback only while automatic simulation remains active.

### UI-INFRA-002.1: Reuse Tkinter Scheduling Runtime

**Parent:** UI-STORY-002

**Architecture References:**
- [Chapter 7.1 — Deployment Overview](../../architecture/07-deployment-view.md#71-deployment-overview)
- [Chapter 7.3 — Runtime and Scheduling](../../architecture/07-deployment-view.md#73-runtime-and-scheduling)
- [Chapter 9 — ADR-003](../../architecture/09-architecture-decisions.md#adr-003-use-tkinter-scheduling-without-additional-concurrency)
- [Chapter 9 — ADR-005](../../architecture/09-architecture-decisions.md#adr-005-use-local-docker-and-novnc-for-platform-independent-deployment)

The existing shared Python/Tkinter runtime coverage in
[`SIMULATION-INFRA-001.1`](simulation.md#simulation-infra-0011-execution-environment)
is reused. Automatic scheduling uses Tkinter `after()` in the existing local
process; no threads, workers, services, or additional deployment infrastructure
are introduced.

### Acceptance Scenarios

### SCENARIO 1: Schedule within the local runtime

**Scenario ID**: UI-INFRA-002.1-S1

**GIVEN**
* Python 3.12 and Tkinter are available.

**WHEN**
* Automatic simulation is started.

**THEN**
* Scheduling is handled by the Tkinter event loop.
* No additional process or concurrency service is required.

## UI-STORY-003: Pause Automatic Simulation

**Priority:** Supporting

**Architecture References:**
- [Chapter 2.2 — Functional Constraints](../../architecture/02-constraints.md#22-functional-constraints)
- [Chapter 4.4 — Automatic Simulation Strategy](../../architecture/04-solution-strategy.md#44-automatic-simulation-strategy)
- [Chapter 6.4 — Automatic Simulation](../../architecture/06-runtime-view.md#64-automatic-simulation)
- [Chapter 8.5 — Scheduling and Lifecycle](../../architecture/08-cross-cutting-concepts.md#85-scheduling-and-lifecycle)

**AS A** user
**I WANT** to pause automatic simulation
**SO THAT** I can stop scheduled advancement while keeping the current state available for observation or manual advancement.

### Acceptance Scenarios

### SCENARIO 1: Pause active automatic simulation

**Scenario ID**: UI-STORY-003-S1

**GIVEN**
* Automatic simulation is active.
* The UI retains an active scheduled callback.

**WHEN**
* The user selects Pause.

**THEN**
* Automatic simulation becomes inactive.
* The active scheduled callback is cancelled.
* No further automatic advancement occurs.
* The current grid and generation count remain available for observation or manual advancement.

### SCENARIO 2: Pause inactive simulation safely

**Scenario ID**: UI-STORY-003-S2

**GIVEN**
* Automatic simulation is already paused.
* No active scheduled callback exists.

**WHEN**
* The user selects Pause.

**THEN**
* The operation is idempotent.
* The grid and generation count remain unchanged.
* The UI remains usable for manual advancement or cell configuration.

### UI-FE-003.1: Pause Control

**Parent:** UI-STORY-003

**Architecture References:**
- [Chapter 4.4 — Automatic Simulation Strategy](../../architecture/04-solution-strategy.md#44-automatic-simulation-strategy)
- [Chapter 6.4 — Automatic Simulation](../../architecture/06-runtime-view.md#64-automatic-simulation)

**AS A** user
**I WANT** a Pause control
**SO THAT** I can stop automatic generation advancement.

### Acceptance Scenarios

### SCENARIO 1: Request pause

**Scenario ID**: UI-FE-003.1-S1

**GIVEN**
* Automatic simulation is active.

**WHEN**
* The user activates Pause.

**THEN**
* The UI requests cancellation of the retained callback.
* The UI marks automatic simulation as inactive.
* The current displayed grid and generation count are preserved.

### UI-BE-003.1: Cancel Automatic Scheduling

**Parent:** UI-STORY-003

**Architecture References:**
- [Chapter 5.4 — Component Interfaces and Dependencies](../../architecture/05-building-block-view.md#54-component-interfaces-and-dependencies)
- [Chapter 6.4 — Automatic Simulation](../../architecture/06-runtime-view.md#64-automatic-simulation)
- [Chapter 8.5 — Scheduling and Lifecycle](../../architecture/08-cross-cutting-concepts.md#85-scheduling-and-lifecycle)

**AS A** developer
**I WANT** the UI to cancel its scheduled callback on Pause
**SO THAT** automatic advancement stops deterministically without changing Grid State.

### Acceptance Scenarios

### SCENARIO 1: Cancel the active callback

**Scenario ID**: UI-BE-003.1-S1

**GIVEN**
* Automatic simulation is active.
* A callback identifier is retained.

**WHEN**
* Pause is handled.

**THEN**
* Tkinter cancellation is called for the retained callback.
* The callback reference is cleared.
* Grid State is not changed by the pause operation.

### SCENARIO 2: Handle pause without a callback

**Scenario ID**: UI-BE-003.1-S2

**GIVEN**
* Automatic simulation is inactive.
* No callback identifier is retained.

**WHEN**
* Pause is handled.

**THEN**
* No cancellation error occurs.
* Grid State remains unchanged.
* Automatic simulation remains inactive.

### UI-INFRA-003.1: Reuse Tkinter Scheduling Runtime

**Parent:** UI-STORY-003

**Architecture References:**
- [Chapter 7.3 — Runtime and Scheduling](../../architecture/07-deployment-view.md#73-runtime-and-scheduling)
- [Chapter 9 — ADR-003](../../architecture/09-architecture-decisions.md#adr-003-use-tkinter-scheduling-without-additional-concurrency)
- [Chapter 9 — ADR-005](../../architecture/09-architecture-decisions.md#adr-005-use-local-docker-and-novnc-for-platform-independent-deployment)

The shared Tkinter scheduling runtime covered by
[`SIMULATION-INFRA-001.1`](simulation.md#simulation-infra-0011-execution-environment)
and reused by `UI-INFRA-002.1` is also used for cancellation. No additional
process, thread, service, or deployment infrastructure is introduced.

### Acceptance Scenarios

### SCENARIO 1: Cancel scheduling in the local runtime

**Scenario ID**: UI-INFRA-003.1-S1

**GIVEN**
* The local Tkinter event loop owns the active callback.

**WHEN**
* Pause requests callback cancellation.

**THEN**
* Cancellation is handled by the existing Tkinter runtime.
* No external scheduler or service is required.
