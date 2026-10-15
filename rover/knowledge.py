from dataclasses import dataclass, field

from rover.position import Position
from rover.sensing import SensorObservation


@dataclass
class RoverKnowledge:
    _traversability: dict[Position, bool] = field(default_factory=dict)

    def update(self, observation: SensorObservation) -> None:
        for reading in (
            observation.up,
            observation.right,
            observation.down,
            observation.left,
        ):
            self._traversability[reading.position] = reading.traversable

    def is_known(self, position: Position) -> bool:
        return position in self._traversability

    def is_traversable(self, position: Position) -> bool | None:
        return self._traversability.get(position)
