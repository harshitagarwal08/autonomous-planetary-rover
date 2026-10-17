from rover.actions import Action
from rover.autonomy import run_cycle
from rover.environment import Environment
from rover.position import Position
from rover.rover import Rover


def test_run_cycle_senses_selects_and_moves() -> None:
    rover = Rover(
        environment=Environment(width=5, height=5),
        position=Position(2, 2),
    )

    result = run_cycle(rover)

    assert result.action == Action.UP
    assert result.movement is not None
    assert result.movement.moved is True
    assert rover.position == Position(2, 3)
    assert rover.knowledge.is_traversable(Position(2, 3)) is True


def test_run_cycle_does_not_select_an_action_when_no_candidate_exists() -> None:
    rover = Rover(
        environment=Environment(
            width=1,
            height=1,
        ),
        position=Position(0, 0),
    )

    # The only cell is already visited. All adjacent cells are outside
    # the environment, so none can be selected.
    result = run_cycle(rover)

    assert result.action is None
    assert result.movement is None
    assert rover.position == Position(0, 0)
