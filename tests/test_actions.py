import pytest

from rover.actions import Action, displacement_for
from rover.position import Position


@pytest.mark.parametrize(
    ("action", "expected"),
    [
        (Action.UP, Position(0, 1)),
        (Action.DOWN, Position(0, -1)),
        (Action.LEFT, Position(-1, 0)),
        (Action.RIGHT, Position(1, 0)),
        (Action.STAY, Position(0, 0)),
    ],
)
def test_action_displacement(action, expected):
    assert displacement_for(action) == expected


def test_invalid_action_type_is_rejected():
    with pytest.raises(TypeError):
        displacement_for("up")
