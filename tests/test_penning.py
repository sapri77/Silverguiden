"""Unit tests for Penning conversion functions."""

import pytest
from coins_1525.penning import penningar_to_penning, penning_to_penningar


def test_penning_to_penningar() -> None:
  assert penning_to_penningar(1) == 1
  assert penning_to_penningar(24) == 24
  assert penning_to_penningar(0) == 0


def test_penningar_to_penning() -> None:
  assert penningar_to_penning(1) == 1.0
  assert penningar_to_penning(24) == 24.0
  assert penningar_to_penning(0.5) == 0.5


def test_negative_values_raise_error() -> None:
  with pytest.raises(ValueError):
    penning_to_penningar(-1)
  with pytest.raises(ValueError):
    penningar_to_penning(-1)