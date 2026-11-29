"""Test route planning using known traversability."""

from rover.actions import Action
from rover.knowledge import RoverKnowledge
from rover.planner import PlanResult, plan_route
from rover.position import Position
from rover.sensing import SensorObservation, SensorReading


def make_knowledge(
    traversable: set[Position],
) -> RoverKnowledge:
    """Create knowledge containing explicitly known traversable cells."""
    knowledge = RoverKnowledge()

    # Each update records the four adjacent cells.
    # Use observations through the public knowledge interface.
    from rover.sensing import SensorObservation, SensorReading

    for position in traversable:
        knowledge.update(
            SensorObservation(
                up=SensorReading(
                    Position(position.x, position.y + 1),
                    Position(position.x, position.y + 1) in traversable,
                ),
                right=SensorReading(
                    Position(position.x + 1, position.y),
                    Position(position.x + 1, position.y) in traversable,
                ),
                down=SensorReading(
                    Position(position.x, position.y - 1),
                    Position(position.x, position.y - 1) in traversable,
                ),
                left=SensorReading(
                    Position(position.x - 1, position.y),
                    Position(position.x - 1, position.y) in traversable,
                ),
            )
        )

    return knowledge


def test_start_equals_destination_returns_empty_plan() -> None:
    start = Position(0, 0)
    knowledge = RoverKnowledge()

    result = plan_route(start, start, knowledge)

    assert result == PlanResult(actions=())
    assert result.found


def test_finds_shortest_route() -> None:
    start = Position(0, 0)
    destination = Position(1, 1)
    knowledge = make_knowledge(
        {
            Position(0, 0),
            Position(0, 1),
            Position(1, 0),
            Position(1, 1),
        }
    )

    result = plan_route(start, destination, knowledge)

    assert result.actions == (Action.UP, Action.RIGHT)
    assert result.found


def test_unknown_destination_has_no_plan() -> None:
    knowledge = RoverKnowledge()

    result = plan_route(
        Position(0, 0),
        Position(1, 0),
        knowledge,
    )

    assert result.actions is None
    assert not result.found


def test_known_occupied_destination_has_no_plan() -> None:
    knowledge = RoverKnowledge()
    from rover.sensing import SensorObservation, SensorReading

    blocked = Position(1, 0)
    knowledge.update(
        SensorObservation(
            up=SensorReading(Position(0, 1), False),
            right=SensorReading(blocked, False),
            down=SensorReading(Position(0, -1), False),
            left=SensorReading(Position(-1, 0), False),
        )
    )

    result = plan_route(
        Position(0, 0),
        blocked,
        knowledge,
    )

    assert result.actions is None


def test_does_not_use_unknown_intermediate_cells() -> None:
    knowledge = RoverKnowledge()

    # The rover knows that (1, 0) is traversable.
    # The cell (2, 0) remains unknown.
    knowledge.update(
        SensorObservation(
            up=SensorReading(Position(0, 1), False),
            right=SensorReading(Position(1, 0), True),
            down=SensorReading(Position(0, -1), False),
            left=SensorReading(Position(-1, 0), False),
        )
    )

    # The destination is known to be traversable.
    # Its other adjacent cells are known blocked.
    knowledge.update(
        SensorObservation(
            up=SensorReading(Position(3, 2), False),
            right=SensorReading(Position(4, 1), False),
            down=SensorReading(Position(3, 0), True),
            left=SensorReading(Position(2, 1), False),
        )
    )

    start = Position(0, 0)
    unknown_intermediate = Position(2, 0)
    destination = Position(3, 0)

    assert knowledge.is_traversable(destination) is True
    assert knowledge.is_traversable(unknown_intermediate) is None

    result = plan_route(start, destination, knowledge)

    assert result.actions is None


def test_invalid_start_type_is_rejected() -> None:
    import pytest

    with pytest.raises(TypeError):
        plan_route("start", Position(1, 0), RoverKnowledge())  # type: ignore[arg-type]
