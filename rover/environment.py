"""Represent a finite grid containing obstacles."""

from dataclasses import dataclass

from rover.position import Position


@dataclass(frozen=True, slots=True)
class Environment:
    """A finite rectangular grid with fixed obstacle positions."""

    width: int
    height: int
    obstacles: frozenset[Position] = frozenset()

    def __post_init__(self) -> None:
        """Validate the environment configuration."""
        if (
            not isinstance(self.width, int)
            or isinstance(self.width, bool)
            or self.width <= 0
        ):
            raise ValueError("width must be a positive integer")

        if (
            not isinstance(self.height, int)
            or isinstance(self.height, bool)
            or self.height <= 0
        ):
            raise ValueError("height must be a positive integer")

        if not isinstance(self.obstacles, frozenset):
            raise TypeError("obstacles must be a frozenset")

        for obstacle in self.obstacles:
            if not isinstance(obstacle, Position):
                raise TypeError("every obstacle must be a Position")

            if not self.is_within_bounds(obstacle):
                raise ValueError("obstacle must be inside the grid")

    def is_within_bounds(self, position: Position) -> bool:
        """Return whether a position lies within the grid."""
        if not isinstance(position, Position):
            raise TypeError("position must be a Position")

        return 0 <= position.x < self.width and 0 <= position.y < self.height

    def is_traversable(self, position: Position) -> bool:
        """Return whether a position is inside the grid and obstacle-free."""
        return self.is_within_bounds(position) and position not in self.obstacles
