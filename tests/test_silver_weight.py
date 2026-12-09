"""Unit tests for silver weight calculations (Ferding and Öre)."""

import pytest
from silver_weight import calculate_coin_silver_weight


def test_ferding_silver_weight() -> None:
    assert calculate_coin_silver_weight(1, "ferding") == pytest.approx(1.552, abs=0.001)
    assert calculate_coin_silver_weight(16, "ferding") == pytest.approx(24.83)  # 16 ferding equals 1 daler
    assert calculate_coin_silver_weight(0, "ferding") == 0


def test_ore_silver_weight() -> None:
    assert calculate_coin_silver_weight(1, "ore") == pytest.approx(0.776, abs=0.001)
    assert calculate_coin_silver_weight(32, "ore") == pytest.approx(24.83)  # 32 öre equals 1 daler
    assert calculate_coin_silver_weight(0, "ore") == 0


def test_ferding_and_ore_negative_amount_raises_error() -> None:
    with pytest.raises(ValueError):
        calculate_coin_silver_weight(-1, "ferding")
    with pytest.raises(ValueError):
        calculate_coin_silver_weight(-1, "ore")