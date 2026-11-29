import pytest

from rover.environment import Environment
from rover.position import Position
from rover.rover import Rover
from rover.simulation import SimulationStatus, run_simulation


def test_simulation_returns_success_when_destination_is_initial_position():
    environment = Environment(width=1, height=1)
    rover = Rover(environment, Position(0, 0))

    result = run_simulation(rover, Position(0, 0), max_cycles=10)

    assert result.status is SimulationStatus.DESTINATION_REACHED
    assert result.cycles == 0


def test_simulation_returns_success_when_destination_is_reached():
    environment = Environment(width=2, height=1)
    rover = Rover(environment, Position(0, 0))

    result = run_simulation(rover, Position(1, 0), max_cycles=1)

    assert result.status is SimulationStatus.DESTINATION_REACHED
    assert result.cycles == 1
    assert rover.position == Position(1, 0)


def test_simulation_terminates_when_exploration_is_exhausted():
    environment = Environment(
        width=3,
        height=1,
        obstacles=frozenset({Position(1, 0)}),
    )
    rover = Rover(environment, Position(0, 0))

    result = run_simulation(rover, Position(2, 0), max_cycles=1)

    assert result.status is SimulationStatus.EXPLORATION_EXHAUSTED
    assert result.cycles == 1


def test_simulation_stops_when_maximum_cycles_are_reached():
    environment = Environment(width=4, height=1)
    rover = Rover(environment, Position(0, 0))

    result = run_simulation(rover, Position(3, 0), max_cycles=1)

    assert result.status is SimulationStatus.MAX_CYCLES_REACHED
    assert result.cycles == 1
    assert rover.position == Position(1, 0)


def test_simulation_rejects_destination_outside_environment():
    environment = Environment(width=2, height=2)
    rover = Rover(environment, Position(0, 0))

    with pytest.raises(ValueError):
        run_simulation(rover, Position(2, 0), max_cycles=10)


def test_simulation_rejects_destination_on_obstacle():
    environment = Environment(
        width=2,
        height=2,
        obstacles=frozenset({Position(1, 0)}),
    )
    rover = Rover(environment, Position(0, 0))

    with pytest.raises(ValueError):
        run_simulation(rover, Position(1, 0), max_cycles=10)


@pytest.mark.parametrize("max_cycles", [0, -1])
def test_simulation_rejects_non_positive_cycle_limit(max_cycles):
    environment = Environment(width=2, height=2)
    rover = Rover(environment, Position(0, 0))

    with pytest.raises(ValueError):
        run_simulation(rover, Position(1, 1), max_cycles)


@pytest.mark.parametrize("max_cycles", [True, False, 1.5, "10", None])
def test_simulation_rejects_invalid_cycle_limit_types(max_cycles):
    environment = Environment(width=2, height=2)
    rover = Rover(environment, Position(0, 0))

    with pytest.raises(TypeError):
        run_simulation(rover, Position(1, 1), max_cycles)


def test_simulation_rejects_invalid_rover_type():
    with pytest.raises(TypeError):
        run_simulation(None, Position(0, 0), max_cycles=10)


def test_simulation_rejects_invalid_destination_type():
    environment = Environment(width=2, height=2)
    rover = Rover(environment, Position(0, 0))

    with pytest.raises(TypeError):
        run_simulation(rover, (1, 1), max_cycles=10)
