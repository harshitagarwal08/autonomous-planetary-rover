from dataclasses import dataclass

from rover.actions import Action, displacement_for
from rover.environment import Environment
from rover.position import Position


@dataclass(frozen=True)
class SensorReading:
    position: Position
    traversable: bool


@dataclass(frozen=True)
class SensorObservation:
    up: SensorReading
    right: SensorReading
    down: SensorReading
    left: SensorReading


def observe(
    position: Position,
    environment: Environment,
) -> SensorObservation:
    readings: dict[Action, SensorReading] = {}

    for action in (Action.UP, Action.RIGHT, Action.DOWN, Action.LEFT):
        displacement = displacement_for(action)
        adjacent_position = position.translated(
            displacement.x,
            displacement.y,
        )

        readings[action] = SensorReading(
            position=adjacent_position,
            traversable=environment.is_traversable(adjacent_position),
        )

    return SensorObservation(
        up=readings[Action.UP],
        right=readings[Action.RIGHT],
        down=readings[Action.DOWN],
        left=readings[Action.LEFT],
    )
