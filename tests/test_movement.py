"""Test movement transitions."""

import pytest

from rover.actions import Action
from rover.environment import Environment
from rover.movement import attempt_move
from rover.position import Position


@pytest.fixture
def environment() -> Environment:
    return Environment(
        width=5,
        height=4,
        obstacles=frozenset({Position(2, 1)}),
    )


def test_move_to_traversable_position(environment: Environment) -> None:
    result = attempt_move(
        Position(1, 2),
        Action.RIGHT,
        environment,
    )

    assert result.position == Position(2, 2)
    assert result.moved


def test_move_into_obstacle_is_blocked(environment: Environment) -> None:
    start = Position(1, 1)

    result = attempt_move(start, Action.RIGHT, environment)

    assert result.position == start
    assert not result.moved


def test_move_outside_grid_is_blocked(environment: Environment) -> None:
    start = Position(4, 2)

    result = attempt_move(start, Action.RIGHT, environment)

    assert result.position == start
    assert not result.moved


def test_stay_preserves_position(environment: Environment) -> None:
    start = Position(1, 1)

    result = attempt_move(start, Action.STAY, environment)

    assert result.position == start
    assert not result.moved


def test_invalid_current_position_type(environment: Environment) -> None:
    with pytest.raises(TypeError):
        attempt_move((1, 1), Action.UP, environment)  # type: ignore[arg-type]


def test_invalid_action_type(environment: Environment) -> None:
    with pytest.raises(TypeError):
        attempt_move(Position(1, 1), "up", environment)  # type: ignore[arg-type]


def test_non_traversable_current_position(environment: Environment) -> None:
    with pytest.raises(ValueError):
        attempt_move(Position(2, 1), Action.UP, environment)
