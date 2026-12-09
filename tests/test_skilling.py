"""Unit tests for Skilling conversion functions."""

import pytest
from coins_1790.skilling import skilling_to_penningar, penningar_to_skilling


def test_skilling_to_penningar() -> None:
    assert skilling_to_penningar(1) == 16
    assert skilling_to_penningar(24) == 384
    assert skilling_to_penningar(0.5) == 8
    assert skilling_to_penningar(0) == 0


def test_penningar_to_skilling() -> None:
    assert penningar_to_skilling(16) == 1
    assert penningar_to_skilling(384) == 24
    assert penningar_to_skilling(8) == 0.5
    assert penningar_to_skilling(0) == 0


def test_negative_values_raise_error() -> None:
    with pytest.raises(ValueError):
        skilling_to_penningar(-1)
    with pytest.raises(ValueError):
        penningar_to_skilling(-16)