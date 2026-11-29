from rover.actions import Action
from rover.decision import select_action
from rover.environment import Environment
from rover.position import Position
from rover.rover import Rover


def test_select_action_returns_none_without_knowledge() -> None:
    rover = Rover(
        environment=Environment(width=5, height=5),
        position=Position(2, 2),
    )

    assert select_action(rover) is None


def test_select_action_selects_known_traversable_cell() -> None:
    rover = Rover(
        environment=Environment(width=5, height=5),
        position=Position(2, 2),
    )
    rover.sense()

    assert select_action(rover) == Action.UP


def test_select_action_skips_known_blocked_cell() -> None:
    rover = Rover(
        environment=Environment(
            width=5,
            height=5,
            obstacles=frozenset({Position(2, 3)}),
        ),
        position=Position(2, 2),
    )
    rover.sense()

    assert select_action(rover) == Action.RIGHT


def test_select_action_backtracks_through_visited_cells() -> None:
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

    assert select_action(rover) == Action.DOWN
