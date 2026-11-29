"""Select rover actions using its stored knowledge."""

from rover.actions import Action
from rover.exploration import select_exploration_action
from rover.rover import Rover


def select_action(rover: Rover) -> Action | None:
    """Select an action toward the nearest reachable unknown area."""
    return select_exploration_action(rover)
