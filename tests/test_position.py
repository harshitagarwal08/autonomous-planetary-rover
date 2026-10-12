from dataclasses import FrozenInstanceError

import pytest

from rover.position import Position


def test_position_stores_coordinates():
    position = Position(2, 3)

    assert position.x == 2
    assert position.y == 3


def test_translation_returns_new_position():
    original = Position(2, 3)

    result = original.translated(1, -1)

    assert result == Position(3, 2)
    assert original == Position(2, 3)


def test_position_is_immutable():
    position = Position(2, 3)

    with pytest.raises(FrozenInstanceError):
        position.x = 5
