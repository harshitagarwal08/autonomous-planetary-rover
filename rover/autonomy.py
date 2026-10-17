"""Coordinate one cycle of autonomous rover operation."""

from dataclasses import dataclass

from rover.actions import Action
from rover.decision import select_action
from rover.movement import MovementResult
from rover.rover import Rover
from rover.sensing import SensorObservation


@dataclass(frozen=True)
class AutonomyResult:
    """Describe the outcome of one autonomous cycle."""

    observation: SensorObservation
    action: Action | None
    movement: MovementResult | None


def run_cycle(rover: Rover) -> AutonomyResult:
    """Sense, select an action, and execute at most one action."""
    observation = rover.sense()
    action = select_action(rover)

    if action is None:
        return AutonomyResult(
            observation=observation,
            action=None,
            movement=None,
        )

    movement = rover.execute(action)

    return AutonomyResult(
        observation=observation,
        action=action,
        movement=movement,
    )
