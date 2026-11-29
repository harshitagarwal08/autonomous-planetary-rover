"""Choose actions that advance exploration of unknown areas."""

from collections import deque

from rover.actions import Action, displacement_for
from rover.position import Position
from rover.rover import Rover


def select_exploration_action(rover: Rover) -> Action | None:
    """Move toward the nearest reachable frontier of known territory."""

    if not isinstance(rover, Rover):
        raise TypeError("rover must be a Rover")

    directions = (
        Action.UP,
        Action.RIGHT,
        Action.DOWN,
        Action.LEFT,
    )

    start = rover.position
    frontier = deque([start])
    discovered = {start}
    predecessors: dict[Position, tuple[Position, Action]] = {}

    while frontier:
        current = frontier.popleft()

        has_unknown_neighbor = any(
            rover.knowledge.is_traversable(
                current.translated(
                    displacement_for(action).x,
                    displacement_for(action).y,
                )
            )
            is None
            for action in directions
        )

        if current != start and has_unknown_neighbor:
            position = current

            while predecessors[position][0] != start:
                position = predecessors[position][0]

            return predecessors[position][1]

        for action in directions:
            displacement = displacement_for(action)
            neighbor = current.translated(
                displacement.x,
                displacement.y,
            )

            if neighbor in discovered:
                continue

            if rover.knowledge.is_traversable(neighbor) is not True:
                continue

            discovered.add(neighbor)
            predecessors[neighbor] = (current, action)
            frontier.append(neighbor)

    return None
