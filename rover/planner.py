"""Plan routes using the rover's known world model."""

from collections import deque
from dataclasses import dataclass

from rover.actions import Action, displacement_for
from rover.knowledge import RoverKnowledge
from rover.position import Position


@dataclass(frozen=True, slots=True)
class PlanResult:
    """Represent the outcome of a planning attempt."""

    actions: tuple[Action, ...] | None

    @property
    def found(self) -> bool:
        """Return whether a route was found."""
        return self.actions is not None


def plan_route(
    start: Position,
    destination: Position,
    knowledge: RoverKnowledge,
) -> PlanResult:
    """Find a shortest known route to the destination."""
    if not isinstance(start, Position):
        raise TypeError("start must be a Position")

    if not isinstance(destination, Position):
        raise TypeError("destination must be a Position")

    if not isinstance(knowledge, RoverKnowledge):
        raise TypeError("knowledge must be RoverKnowledge")

    if start == destination:
        return PlanResult(actions=())

    directions = (
        Action.UP,
        Action.RIGHT,
        Action.DOWN,
        Action.LEFT,
    )

    frontier = deque([start])
    discovered = {start}
    predecessors: dict[Position, tuple[Position, Action]] = {}

    while frontier:
        current = frontier.popleft()

        for action in directions:
            displacement = displacement_for(action)
            neighbor = Position(
                current.x + displacement.x,
                current.y + displacement.y,
            )

            if neighbor in discovered:
                continue

            if knowledge.is_traversable(neighbor) is not True:
                continue

            discovered.add(neighbor)
            predecessors[neighbor] = (current, action)

            if neighbor == destination:
                actions: list[Action] = []
                position = destination

                while position != start:
                    previous, step = predecessors[position]
                    actions.append(step)
                    position = previous

                actions.reverse()
                return PlanResult(actions=tuple(actions))

            frontier.append(neighbor)

    return PlanResult(actions=None)
