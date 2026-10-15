from rover.environment import Environment
from rover.position import Position
from rover.sensing import SensorReading, observe


def test_observe_reports_adjacent_cells() -> None:
    environment = Environment(
        width=5,
        height=4,
        obstacles=frozenset({Position(2, 1)}),
    )

    observation = observe(Position(1, 1), environment)

    assert observation.up == SensorReading(
        position=Position(1, 2),
        traversable=True,
    )
    assert observation.right == SensorReading(
        position=Position(2, 1),
        traversable=False,
    )
    assert observation.down == SensorReading(
        position=Position(1, 0),
        traversable=True,
    )
    assert observation.left == SensorReading(
        position=Position(0, 1),
        traversable=True,
    )


def test_observe_reports_outside_cells_as_not_traversable() -> None:
    environment = Environment(width=3, height=3)

    observation = observe(Position(0, 0), environment)

    assert observation.down.position == Position(0, -1)
    assert observation.down.traversable is False
    assert observation.left.position == Position(-1, 0)
    assert observation.left.traversable is False
