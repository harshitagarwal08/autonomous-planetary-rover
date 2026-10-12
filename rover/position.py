"""Represent positions in the rover's two-dimensional grid."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Position:
    """An integer coordinate in the rover's grid."""

    x: int
    y: int

    def translated(self, dx: int, dy: int) -> "Position":
        """Return a new position translated by the given displacement."""
        return Position(self.x + dx, self.y + dy)
