# Autonomous Planetary Rover

A learning project focused on progressively developing an autonomous planetary rover system through iterative software development.

The project aims to build practical understanding of autonomous systems, robotics software, simulation, navigation, software architecture, and systems engineering. Development proceeds incrementally, with each capability introduced through defined requirements, design decisions, implementation, and testing.

## Project Overview

The project currently uses a discrete two-dimensional grid simulation as its initial environment for developing autonomous rover capabilities.

The rover operates using environmental observations and maintains its own internal knowledge of the environment. It can explore previously unknown areas, plan routes through known traversable positions, and navigate toward a specified destination.

The project is designed to evolve toward more sophisticated autonomous capabilities as development progresses.

## Current Capabilities

The current implementation includes:

- **Environment representation:** A discrete grid containing traversable and obstructed positions.
- **Rover movement:** Discrete movement actions with movement-result reporting.
- **Environmental sensing:** Four-directional sensing of adjacent positions.
- **Internal knowledge:** A sparse representation of discovered environmental traversability.
- **Exploration:** Breadth-first search (BFS) for identifying and reaching exploration frontiers.
- **Path planning:** BFS-based route planning through known traversable positions.
- **Goal-directed navigation:** Destination-oriented decision-making with exploration as a fallback when no known route exists.
- **Autonomy execution:** A cycle that performs sensing, knowledge updates, decision-making, and movement.
- **Simulation execution:** Repeated autonomy cycles with defined termination conditions.

The planner operates using the rover's internal knowledge rather than direct access to the complete environment.

## Technology Stack

| Component              | Technology |
| ---------------------- | ---------- |
| Programming language   | Python     |
| Testing                | pytest     |
| Linting and formatting | Ruff       |
| Version control        | Git        |

## Getting Started

### Requirements

- Python 3.11 or later
- Git

### Development Setup

Clone the repository:

```bash
git clone <repository-url>
cd autonomous-planetary-rover
```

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

Execute the automated test suite:

```bash
pytest
```

### Check Code Quality

Run Ruff linting:

```bash
ruff check .
```

Check formatting:

```bash
ruff format --check .
```

## Project Structure

The project separates implementation into modules according to their responsibilities.

| Module             | Responsibility                       |
| ------------------ | ------------------------------------ |
| `environment.py`   | Simulated environment representation |
| `position.py`      | Grid position representation         |
| `actions.py`       | Movement actions                     |
| `movement.py`      | Movement execution                   |
| `rover.py`         | Rover state and interfaces           |
| `sensing.py`       | Environmental observations           |
| `knowledge.py`     | Internal environmental knowledge     |
| `decision.py`      | General exploration decisions        |
| `exploration.py`   | Exploration frontier identification  |
| `planner.py`       | Route planning                       |
| `goal_decision.py` | Goal-directed action selection       |
| `autonomy.py`      | Individual autonomy cycles           |
| `simulation.py`    | Repeated simulation execution        |

## Documentation

Project documentation is maintained separately to distinguish system requirements, architecture, design, and development practices.

See the [Documentation Index](docs/README.md) for the available documents and their organization.

## Development Status

The project is under active development.

The initial grid-based simulation and its foundational autonomous navigation capabilities have been implemented. Further development will progressively extend the system's capabilities while maintaining modularity, testability, and consistency between requirements, design, and implementation.

Potential future development areas include:

- More sophisticated environmental perception and world modelling
- Improved planning and replanning
- Localization
- Motion and control models
- More realistic environmental simulation
- Physical rover integration

These are potential development directions, not currently implemented capabilities.

## AI-Assisted Development

AI tools are used as part of the development process. The project author remains responsible for the code, design decisions, verification, and resulting defects.

See [AI-Assisted Development](docs/ai-assisted-development.md) for further details.
