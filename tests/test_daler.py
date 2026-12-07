"""Unit tests for Daler / Riksdaler conversion functions."""

import pytest
from coins_1525.daler import daler_to_penningar, penningar_to_daler


def test_daler_to_penningar() -> None:
    assert daler_to_penningar(1) == 768
    assert daler_to_penningar(0.5) == 384  # 0.5 daler equals 2 mark (384 penningar)
    assert daler_to_penningar(0) == 0


def test_penningar_to_daler() -> None:
    assert penningar_to_daler(768) == 1.0
    assert penningar_to_daler(384) == 0.5
    assert penningar_to_daler(1536) == 2.0


def test_negative_values_raise_error() -> None:
    with pytest.raises(ValueError):
        daler_to_penningar(-1)
    with pytest.raises(ValueError):
        penningar_to_daler(-768)