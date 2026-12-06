"""Unit tests for Fyrk conversion functions."""

import pytest
from coins_1525.fyrk import fyrk_to_penningar, penningar_to_fyrk


def test_fyrk_to_penningar() -> None:
  assert fyrk_to_penningar(1) == 6
  assert fyrk_to_penningar(4) == 24  # 4 fyrk equals 1 öre (24 penningar)
  assert fyrk_to_penningar(0) == 0


def test_penningar_to_fyrk() -> None:
  assert penningar_to_fyrk(6) == 1.0
  assert penningar_to_fyrk(24) == 4.0
  assert penningar_to_fyrk(3) == 0.5


def test_negative_values_raise_error() -> None:
  with pytest.raises(ValueError):
    fyrk_to_penningar(-1)
  with pytest.raises(ValueError):
    penningar_to_fyrk(-6)