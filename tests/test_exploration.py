"""Test exploration decisions."""

import pytest

from rover.actions import Action
from rover.environment import Environment
from rover.exploration import select_exploration_action
from rover.position import Position
from rover.rover import Rover


def test_exploration_rejects_invalid_rover() -> None:
    with pytest.raises(TypeError):
        select_exploration_action("not a rover")  # type: ignore[arg-type]


def test_exploration_backtracks_toward_an_unknown_area() -> None:
    rover = Rover(
        environment=Environment(
            width=4,
            height=3,
            obstacles=frozenset(
                {
                    Position(1, 0),
                    Position(1, 2),
                }
            ),
        ),
        position=Position(0, 0),
    )

    rover.sense()
    rover.execute(Action.UP)
    rover.sense()
    rover.execute(Action.UP)
    rover.sense()

    assert rover.position == Position(0, 2)
    assert select_exploration_action(rover) is Action.DOWN
