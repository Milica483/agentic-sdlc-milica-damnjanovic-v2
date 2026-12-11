# 7. Deployment View

## 7.1 Deployment Overview

The application is deployed as a local desktop process on the user's
computer. There is no server, database, network service, or distributed
runtime. The Python 3.12 runtime hosts the single Tkinter modular monolith.

The application contains the User Interface, Grid State, and Simulation Engine
modules and runs them in the same process and address space.

## 7.2 Deployment Nodes

| Node | Runtime | Deployed artifact | Responsibility |
|---|---|---|---|
| User's Computer | Desktop operating system | Local application files and Python environment | Provides the operating-system process and display used by the user. |
| Python Runtime | Python 3.12 with Tkinter | Game of Life Desktop Application | Runs the modular monolith and owns the Tkinter event loop. |

The in-memory grid exists inside the application process and is not deployed
as a separate data store.

![Local deployment diagram](diagrams/deployment-local.svg)

Source: [`deployment-local.puml`](diagrams/deployment-local.puml)

## 7.3 Runtime and Scheduling

- The application starts as one local Python process.
- Tkinter owns the event loop and UI callbacks.
- Automatic simulation uses Tkinter's `after()` scheduling facility.
- No worker threads, background services, Docker containers, or external
  processes are required.
- Starting an already active simulation does not create another scheduled
  callback.

## 7.4 Data and Lifecycle

- Grid state and generation count are held only in process memory.
- Closing the application loses the current simulation state.
- Reset clears the in-memory grid and resets the generation count to zero.
- No deployment-managed persistence, backup, migration, or replication is
  required.

## 7.5 Operational Implications

The deployment is intentionally simple and has no service-to-service
availability concerns. The main operational considerations are the local
Python/Tkinter environment and the performance of generation calculation for
larger fixed-size grids.
