"""Define movement actions and their grid displacements."""

from enum import Enum

from rover.position import Position


class Action(Enum):
    """A movement command available to the rover."""

    UP = "up"
    DOWN = "down"
    LEFT = "left"
    RIGHT = "right"
    STAY = "stay"


def displacement_for(action: Action) -> Position:
    """Return the displacement associated with an action."""
    displacements = {
        Action.UP: Position(0, 1),
        Action.DOWN: Position(0, -1),
        Action.LEFT: Position(-1, 0),
        Action.RIGHT: Position(1, 0),
        Action.STAY: Position(0, 0),
    }

    if not isinstance(action, Action):
        raise TypeError("action must be an Action")

    return displacements[action]
