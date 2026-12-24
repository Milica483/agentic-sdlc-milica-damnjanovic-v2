# Conway's Game of Life

A Dockerized Conway's Game of Life kata that demonstrates an agentic software
development lifecycle from architecture and requirements through TDD, CI/CD,
and documentation.

## What This Kata Solves

The application lets a user configure a fixed-size grid, advance Conway's
Game of Life one generation at a time, and run or pause automatic simulation.
It preserves grid and generation state while controls are used and provides a
browser-accessible local Tkinter desktop through noVNC.

## Course Progress

- [x] Module 1: Git — workflow agent
- [x] Module 2: Software Architecture — arc42 design agent
- [x] Module 3: Software Requirements — user story derivation agent
- [x] Module 4: CI/CD — deployment pipeline agent
- [x] Module 5: TDD/BDD — OpenCode agent and GRID-STORY-001 delivery
- [x] Module 6: Final Project — individual kata using all agents

## Tech Stack and Architecture

- **Python 3.12** with Tkinter for the desktop UI
- **pytest** for scenario-focused automated tests
- **Docker** for the reproducible runtime and test boundary
- **Xvfb, x11vnc, and noVNC** for local browser access to the UI
- **Sphinx, MyST, and the Wagtail theme** for project documentation

The application is a modular monolith with clear responsibilities:

- `Simulation Engine` calculates the next generation using Conway's rules.
- `GridState` owns cells, dimensions, and the generation counter.
- `UserInterface` coordinates rendering, manual controls, and Tkinter
  scheduling.
- `Tkinter Application` builds the controls and exposes the local desktop
  through Docker's display bridge.

## Build and Run Locally

Build and run the automated test image:

```bash
docker build -t game-of-life-tests .
docker run --rm game-of-life-tests
```

Start the browser-accessible application with Docker Compose:

```bash
docker compose up --build
```

Open [http://localhost:6080/vnc.html](http://localhost:6080/vnc.html) in a
browser. The Compose port mapping binds noVNC to the local host only. Stop the
disposable deployment with:

```bash
docker compose down
```

## Running Tests

Run the test suite locally:

```bash
python -m pytest tests/ -v --tb=short
```

The Docker test image runs the same suite in the supported Python/Tkinter
runtime. CI builds the image and runs the tests on every push.

## Documentation

The complete documentation site includes this README, all arc42 architecture
chapters, and the user-story inventory and bundles:

- [Live Sphinx documentation](https://milica483.github.io/agentic-sdlc-milica-damnjanovic-v2/)
- [Architecture documentation](https://github.com/Milica483/agentic-sdlc-milica-damnjanovic-v2/blob/main/docs/architecture/01-introduction-and-goals.md)
- [User-story inventory](https://github.com/Milica483/agentic-sdlc-milica-damnjanovic-v2/blob/main/docs/user-stories/README.md)

Build the site locally with:

```bash
pip install -r docs/requirements.txt
make -C docs html
```

## Project Structure

```text
.
├── src/                    # Application and simulation implementation
├── tests/                  # GIVEN-WHEN-THEN scenario tests
├── docs/
│   ├── architecture/       # arc42 chapters and PlantUML diagrams
│   ├── user-stories/       # story inventory and bundles
│   ├── conf.py             # Sphinx configuration
│   └── index.rst           # Documentation site entry point
├── scripts/                # Local startup and development helpers
├── Dockerfile              # Reproducible test image
├── docker-compose.yml      # Local browser-accessible deployment
└── LICENSE                 # MIT license
```

## PlantUML Setup

Diagram generation requires Java, Graphviz, and the PlantUML JAR at
`$HOME/.local/share/plantuml/plantuml.jar`. Run `./setup.sh` from the Agentic
SDLC course repository to install the required tools.

To generate and validate all architecture diagrams manually:

```bash
java -jar "$HOME/.local/share/plantuml/plantuml.jar" -tsvg docs/architecture/diagrams/*.puml
```

The pre-commit hook automatically generates and validates SVG files when
committing PlantUML diagrams.

## Author

**Milica Damnjanovic**

Repository: [Milica483/agentic-sdlc-milica-damnjanovic-v2](https://github.com/Milica483/agentic-sdlc-milica-damnjanovic-v2)
