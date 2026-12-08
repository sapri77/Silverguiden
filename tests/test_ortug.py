"""Unit tests for Örtug conversion functions."""

import pytest
from coins_1525.ortug import ortug_to_penningar, penningar_to_ortug

def test_ortug_to_penningar() -> None:
    assert ortug_to_penningar(1) == 8
    assert ortug_to_penningar(3) == 24
    assert ortug_to_penningar(0.5) == 4
    assert ortug_to_penningar(0) == 0

def test_penningar_to_ortug() -> None:
    assert penningar_to_ortug(8) == 1.0
    assert penningar_to_ortug(24) == 3.0
    assert penningar_to_ortug(4) == 0.5
    assert penningar_to_ortug(0) == 0.0

def test_negative_values_raise_error() -> None:
    with pytest.raises(ValueError):
        ortug_to_penningar(-1)
    with pytest.raises(ValueError):
        penningar_to_ortug(-8)