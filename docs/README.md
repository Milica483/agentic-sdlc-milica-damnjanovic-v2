# Agentic SDLC: Building a Software Factory

This course explores how to build an agentic software development lifecycle, from architecture and requirements through delivery, testing, and a final software factory project.

## Course Progress

- [x] Module 1: Git — workflow agent
- [x] Module 2: Software Architecture — arc42 design agent
- [x] Module 3: Software Requirements — user story derivation agent
- [x] Module 4: CI/CD — deployment pipeline agent
- [x] Module 5: TDD/BDD — OpenCode agent and GRID-STORY-001 delivery
- [ ] Module 6: Final Project — individual kata using all agents

## PlantUML Setup

Diagram generation requires:

- Java
- Graphviz
- PlantUML JAR at `$HOME/.local/share/plantuml/plantuml.jar`

Run `./setup.sh` from the Agentic SDLC course repository
to install the required tools.

To generate and validate all architecture diagrams manually:

```bash
java -jar "$HOME/.local/share/plantuml/plantuml.jar" -tsvg docs/architecture/diagrams/*.puml
```

The pre-commit hook automatically generates and validates SVG
files when committing PlantUML diagrams.

## Local Docker deployment

Docker is the supported local deployment boundary for the Tkinter application.
Start the application and its browser-accessible virtual display with:

```bash
docker compose up --build
```

Open [http://localhost:6080/vnc.html](http://localhost:6080/vnc.html) in a
browser. The Compose port mapping binds noVNC to the local host only.

Stop the disposable deployment with:

```bash
docker compose down
```
