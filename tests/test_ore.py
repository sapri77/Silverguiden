"""Unit tests for Öre conversion functions."""

import pytest
from coins_1525.ore import ore_to_penningar, penningar_to_ore


def test_ore_to_penningar() -> None:
    assert ore_to_penningar(1) == 24
    assert ore_to_penningar(2) == 48
    assert ore_to_penningar(0) == 0


def test_penningar_to_ore() -> None:
    assert penningar_to_ore(24) == 1.0
    assert penningar_to_ore(48) == 2.0
    assert penningar_to_ore(12) == 0.5


def test_negative_values_raise_error() -> None:
    with pytest.raises(ValueError):
        ore_to_penningar(-1)
    with pytest.raises(ValueError):
        penningar_to_ore(-24)