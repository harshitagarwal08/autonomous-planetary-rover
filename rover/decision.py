"""Select rover actions using its stored knowledge."""

from rover.actions import Action, displacement_for
from rover.rover import Rover


def select_action(rover: Rover) -> Action | None:
    """Select an unvisited, known-traversable adjacent cell."""
    for action in (Action.UP, Action.RIGHT, Action.DOWN, Action.LEFT):
        displacement = displacement_for(action)
        candidate = rover.position.translated(
            displacement.x,
            displacement.y,
        )

        if candidate in rover.visited:
            continue

        if rover.knowledge.is_traversable(candidate) is not True:
            continue

        return action

    return None
