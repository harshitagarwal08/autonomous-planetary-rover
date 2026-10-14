"""Apply movement actions within an environment."""

from dataclasses import dataclass

from rover.actions import Action, displacement_for
from rover.environment import Environment
from rover.position import Position


@dataclass(frozen=True, slots=True)
class MovementResult:
    """Represent the result of a movement attempt."""

    position: Position
    moved: bool


def attempt_move(
    position: Position,
    action: Action,
    environment: Environment,
) -> MovementResult:
    """Attempt a movement and return the resulting position and status."""
    if not isinstance(position, Position):
        raise TypeError("position must be a Position")

    if not isinstance(action, Action):
        raise TypeError("action must be an Action")

    if not isinstance(environment, Environment):
        raise TypeError("environment must be an Environment")

    if not environment.is_traversable(position):
        raise ValueError("current position must be traversable")

    displacement = displacement_for(action)
    candidate = position.translated(displacement.x, displacement.y)

    if not environment.is_traversable(candidate):
        return MovementResult(position=position, moved=False)

    return MovementResult(position=candidate, moved=candidate != position)
