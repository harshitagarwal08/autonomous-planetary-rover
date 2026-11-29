"""Test autonomous exploration toward a destination."""

from rover.autonomy import run_cycle
from rover.environment import Environment
from rover.position import Position
from rover.rover import Rover


def test_rover_explores_and_reaches_destination() -> None:
    destination = Position(2, 2)
    rover = Rover(
        environment=Environment(width=3, height=3),
        position=Position(0, 0),
    )

    for _ in range(20):
        if rover.position == destination:
            break

        result = run_cycle(rover, destination)

        if result.movement is not None:
            assert result.movement.moved

    assert rover.position == destination


def test_rover_backtracks_from_dead_end_to_find_destination() -> None:
    destination = Position(3, 0)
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

    for _ in range(30):
        if rover.position == destination:
            break

        run_cycle(rover, destination)

    assert rover.position == destination
