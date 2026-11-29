"""Test destination-directed action selection."""

from rover.actions import Action
from rover.environment import Environment
from rover.goal_decision import select_goal_action
from rover.position import Position
from rover.rover import Rover


def test_select_goal_action_follows_known_route() -> None:
    rover = Rover(
        environment=Environment(width=5, height=5),
        position=Position(2, 2),
    )
    rover.sense()

    action = select_goal_action(rover, Position(2, 3))

    assert action == Action.UP


def test_select_goal_action_explores_when_no_route_is_known() -> None:
    rover = Rover(
        environment=Environment(width=5, height=5),
        position=Position(2, 2),
    )
    rover.sense()

    action = select_goal_action(rover, Position(4, 4))

    assert action == Action.UP


def test_select_goal_action_returns_none_at_destination() -> None:
    destination = Position(2, 2)
    rover = Rover(
        environment=Environment(width=5, height=5),
        position=destination,
    )

    action = select_goal_action(rover, destination)

    assert action is None
