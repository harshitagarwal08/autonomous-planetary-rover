"""Test the environment model."""

import pytest

from rover.environment import Environment
from rover.position import Position


def test_position_inside_grid_is_traversable() -> None:
    environment = Environment(width=5, height=4)

    assert environment.is_within_bounds(Position(0, 0))
    assert environment.is_within_bounds(Position(4, 3))
    assert environment.is_traversable(Position(2, 1))


def test_position_outside_grid_is_not_traversable() -> None:
    environment = Environment(width=5, height=4)

    assert not environment.is_within_bounds(Position(5, 3))
    assert not environment.is_within_bounds(Position(2, 4))
    assert not environment.is_traversable(Position(-1, 0))


def test_obstacle_is_not_traversable() -> None:
    obstacle = Position(2, 1)
    environment = Environment(
        width=5,
        height=4,
        obstacles=frozenset({obstacle}),
    )

    assert environment.is_within_bounds(obstacle)
    assert not environment.is_traversable(obstacle)
    assert environment.is_traversable(Position(2, 2))


@pytest.mark.parametrize("width", [0, -1, True, 2.5])
def test_invalid_width_is_rejected(
    width: int | float | bool,
) -> None:
    with pytest.raises(ValueError):
        Environment(width=width, height=4)


@pytest.mark.parametrize("height", [0, -1, False, 2.5])
def test_invalid_height_is_rejected(
    height: int | float | bool,
) -> None:
    with pytest.raises(ValueError):
        Environment(width=5, height=height)


def test_obstacle_outside_grid_is_rejected() -> None:
    with pytest.raises(ValueError):
        Environment(
            width=5,
            height=4,
            obstacles=frozenset({Position(5, 1)}),
        )


def test_mutable_obstacle_set_is_rejected() -> None:
    with pytest.raises(TypeError):
        Environment(
            width=5,
            height=4,
            obstacles={Position(2, 1)},  # type: ignore[arg-type]
        )
