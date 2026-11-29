"""Coordinate complete rover simulation execution."""

from dataclasses import dataclass
from enum import Enum, auto

from rover.autonomy import run_cycle
from rover.position import Position
from rover.rover import Rover


class SimulationStatus(Enum):
    """Represent the termination status of a simulation."""

    DESTINATION_REACHED = auto()
    EXPLORATION_EXHAUSTED = auto()
    MAX_CYCLES_REACHED = auto()


@dataclass(frozen=True, slots=True)
class SimulationResult:
    """Represent the outcome of a completed simulation."""

    status: SimulationStatus
    cycles: int


def run_simulation(
    rover: Rover,
    destination: Position,
    max_cycles: int,
) -> SimulationResult:
    """Execute autonomy cycles until a termination condition is met."""
    if not isinstance(rover, Rover):
        raise TypeError("rover must be a Rover")

    if not isinstance(destination, Position):
        raise TypeError("destination must be a Position")

    if not isinstance(max_cycles, int) or isinstance(max_cycles, bool):
        raise TypeError("max_cycles must be an integer")

    if max_cycles <= 0:
        raise ValueError("max_cycles must be positive")

    if not rover.environment.is_within_bounds(destination):
        raise ValueError("destination must be inside the environment")

    if not rover.environment.is_traversable(destination):
        raise ValueError("destination must be traversable")

    cycles = 0

    while True:
        if rover.position == destination:
            return SimulationResult(
                status=SimulationStatus.DESTINATION_REACHED,
                cycles=cycles,
            )

        if cycles >= max_cycles:
            return SimulationResult(
                status=SimulationStatus.MAX_CYCLES_REACHED,
                cycles=cycles,
            )

        autonomy_result = run_cycle(rover, destination)
        cycles += 1

        if rover.position == destination:
            return SimulationResult(
                status=SimulationStatus.DESTINATION_REACHED,
                cycles=cycles,
            )

        if autonomy_result.action is None:
            return SimulationResult(
                status=SimulationStatus.EXPLORATION_EXHAUSTED,
                cycles=cycles,
            )
