"""Represent a rover operating within an environment."""

from dataclasses import dataclass, field

from rover.actions import Action
from rover.environment import Environment
from rover.movement import MovementResult, attempt_move
from rover.position import Position


@dataclass(slots=True)
class Rover:
    """Maintain a rover's position within an environment."""

    environment: Environment
    position: Position
    _last_result: MovementResult | None = field(
        default=None,
        init=False,
        repr=False,
    )

    def __post_init__(self) -> None:
        """Validate the rover's initial state."""
        if not isinstance(self.environment, Environment):
            raise TypeError("environment must be an Environment")

        if not isinstance(self.position, Position):
            raise TypeError("position must be a Position")

        if not self.environment.is_traversable(self.position):
            raise ValueError("initial position must be traversable")

    @property
    def last_result(self) -> MovementResult | None:
        """Return the most recent movement result, if available."""
        return self._last_result

    def execute(self, action: Action) -> MovementResult:
        """Execute an action and update the rover's position."""
        result = attempt_move(
            position=self.position,
            action=action,
            environment=self.environment,
        )

        self.position = result.position
        self._last_result = result

        return result
