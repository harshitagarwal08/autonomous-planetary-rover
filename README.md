# Autonomous Planetary Rover

An AI-assisted learning project focused on developing an autonomous planetary rover system through iterative software development.

The project is intended to build practical understanding of software architecture, simulation, autonomous navigation, testing, and engineering practices. Its implementation and scope will evolve as development and learning progress.

## Project Status

The project is in its initial development stage. The position and movement-action models have been implemented, with initial automated tests.

The complete rover system is not yet implemented.

## Getting Started

### Requirements

- Python 3.11 or later
- Git

### Development Setup

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the project and its development dependencies:

```bash
python -m pip install -e ".[dev]"
```

### Run Tests

```bash
pytest
```

### Check Code Quality

```bash
ruff check .
ruff format --check .
```

## Documentation

See the [documentation index](docs/README.md) for the available project documents and an explanation of their organization.

## AI-Assisted Development

AI tools are used as part of the development process. The project author remains responsible for the code, design decisions, testing, and resulting defects.

See [AI-Assisted Development](docs/ai-assisted-development.md) for the project's approach to AI assistance.
