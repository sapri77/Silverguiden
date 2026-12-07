"""Unit tests for Mark conversion functions."""

import pytest
from coins_1525.mark import mark_to_penningar, penningar_to_mark


def test_mark_to_penningar() -> None:
    assert mark_to_penningar(1) == 192
    assert mark_to_penningar(0.5) == 96
    assert mark_to_penningar(0) == 0


def test_penningar_to_mark() -> None:
    assert penningar_to_mark(192) == 1
    assert penningar_to_mark(96) == 0.5
    assert penningar_to_mark(384) == 2


def test_negative_values_raise_error() -> None:
    with pytest.raises(ValueError):
        mark_to_penningar(-1)
    with pytest.raises(ValueError):
        penningar_to_mark(-192)