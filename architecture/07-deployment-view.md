# 7. Deployment View

## 7.1 Deployment Overview

The application is deployed locally as a Docker container. The container
hosts the unchanged Python 3.12 Tkinter modular monolith, a virtual display,
and a noVNC browser bridge. The user opens the locally published noVNC endpoint
in a standard browser; no host-specific GUI integration is required.

Docker and noVNC are deployment infrastructure only. The User Interface, Grid
State, and Simulation Engine remain modules in one Python process and address
space.

## 7.2 Deployment Nodes

| Node | Runtime | Deployed artifact | Responsibility |
|---|---|---|---|
| User's Computer | Supported host operating system with Docker Engine and web browser | Local Docker image/container and browser session | Runs the local deployment and provides the user's browser. |
| Docker Container | Linux container runtime | Python 3.12, Tkinter application, virtual display, and noVNC bridge | Isolates the deployment and exposes the desktop UI through a local browser endpoint. |
| Python Application Process | Python 3.12 with Tkinter | Game of Life Desktop Application | Runs the modular monolith and owns the Tkinter event loop. |
| noVNC Bridge | noVNC/websockify and local virtual display | Browser access endpoint | Transports the containerized desktop display to the local browser; it contains no domain logic. |

The in-memory grid exists inside the application process and is not deployed
as a separate data store.

![Local deployment diagram](diagrams/deployment-local.svg)

Source: [`deployment-local.puml`](diagrams/deployment-local.puml)

## 7.3 Runtime and Scheduling

- Docker starts the local display infrastructure and one Python application
  process.
- Tkinter owns the event loop and UI callbacks.
- Automatic simulation uses Tkinter's `after()` scheduling facility.
- The noVNC bridge serves only the local browser access path and does not
  introduce application-level concurrency or service boundaries.
- Starting an already active simulation does not create another scheduled
  callback.

## 7.4 Data and Lifecycle

- Grid state and generation count are held only in process memory.
- Closing the application loses the current simulation state.
- Reset clears the in-memory grid and resets the generation count to zero.
- No deployment-managed persistence, backup, migration, or replication is
  required.

## 7.5 Operational Implications

The deployment is intentionally local and single-user. Operational concerns
are Docker availability, container startup, local endpoint binding, virtual
display/noVNC health, and the performance of generation calculation for larger
fixed-size grids. The container is disposable: closing it loses the in-memory
simulation state.
