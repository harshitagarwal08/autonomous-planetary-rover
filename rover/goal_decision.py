"""Select actions for destination-directed rover operation."""

from rover.actions import Action
from rover.decision import select_action
from rover.planner import plan_route
from rover.position import Position
from rover.rover import Rover


def select_goal_action(
    rover: Rover,
    destination: Position,
) -> Action | None:
    """Move toward a destination or explore if no route is known."""
    if not isinstance(rover, Rover):
        raise TypeError("rover must be a Rover")

    if not isinstance(destination, Position):
        raise TypeError("destination must be a Position")

    if rover.position == destination:
        return None

    result = plan_route(
        start=rover.position,
        destination=destination,
        knowledge=rover.knowledge,
    )

    if result.actions is not None:
        return result.actions[0] if result.actions else None

    return select_action(rover)
