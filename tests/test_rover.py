"""Test the rover model."""

import pytest

from rover.actions import Action
from rover.environment import Environment
from rover.position import Position
from rover.rover import Rover


@pytest.fixture
def environment() -> Environment:
    return Environment(
        width=5,
        height=4,
        obstacles=frozenset({Position(2, 1)}),
    )


def test_rover_initial_position(environment: Environment) -> None:
    rover = Rover(environment, Position(1, 1))

    assert rover.position == Position(1, 1)
    assert rover.last_result is None


def test_rover_updates_position_after_movement(
    environment: Environment,
) -> None:
    rover = Rover(environment, Position(1, 2))

    result = rover.execute(Action.RIGHT)

    assert rover.position == Position(2, 2)
    assert result.position == rover.position
    assert result.moved
    assert rover.last_result == result


def test_rover_stays_in_place_when_blocked(
    environment: Environment,
) -> None:
    rover = Rover(environment, Position(1, 1))

    result = rover.execute(Action.RIGHT)

    assert rover.position == Position(1, 1)
    assert not result.moved


def test_rover_executes_multiple_actions(
    environment: Environment,
) -> None:
    rover = Rover(environment, Position(1, 1))

    rover.execute(Action.UP)
    rover.execute(Action.RIGHT)
    rover.execute(Action.DOWN)

    assert rover.position == Position(2, 2)


def test_rover_rejects_invalid_initial_position(
    environment: Environment,
) -> None:
    with pytest.raises(ValueError):
        Rover(environment, Position(2, 1))


def test_rover_rejects_wrong_environment_type() -> None:
    with pytest.raises(TypeError):
        Rover(None, Position(0, 0))  # type: ignore[arg-type]


def test_rover_rejects_wrong_position_type(
    environment: Environment,
) -> None:
    with pytest.raises(TypeError):
        Rover(environment, (0, 0))  # type: ignore[arg-type]


def test_invalid_action_does_not_change_rover_state(
    environment: Environment,
) -> None:
    rover = Rover(environment, Position(1, 1))

    with pytest.raises(TypeError):
        rover.execute("right")  # type: ignore[arg-type]

    assert rover.position == Position(1, 1)
    assert rover.last_result is None
