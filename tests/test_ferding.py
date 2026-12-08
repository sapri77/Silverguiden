"""Unit tests for Ferding conversion functions."""

import pytest
from coins_1525.ferding import ferding_to_penningar, penningar_to_ferding


def test_ferding_to_penningar() -> None:
  assert ferding_to_penningar(1) == 48
  assert ferding_to_penningar(2) == 96
  assert ferding_to_penningar(4) == 192  # 4 ferding equals 1 mark
  assert ferding_to_penningar(0) == 0


def test_penningar_to_ferding() -> None:
  assert penningar_to_ferding(48) == 1.0
  assert penningar_to_ferding(12) == 0.25
  assert penningar_to_ferding(192) == 4.0


def test_negative_values_raise_error() -> None:
  with pytest.raises(ValueError):
    ferding_to_penningar(-1)
  with pytest.raises(ValueError):
    penningar_to_ferding(-48)