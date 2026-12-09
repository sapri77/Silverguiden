"""Unit tests for silver weight calculations."""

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


def test_skilling_silver_weight() -> None:
    assert calculate_coin_silver_weight(1, "skilling") == pytest.approx(0.517, abs=0.001)
    assert calculate_coin_silver_weight(48, "skilling") == pytest.approx(24.83)  # 48 skilling equals 1 daler
    assert calculate_coin_silver_weight(0, "skilling") == 0


def test_ortug_silver_weight() -> None:
    assert calculate_coin_silver_weight(1, "ortug") == pytest.approx(0.259, abs=0.001)
    assert calculate_coin_silver_weight(96, "ortug") == pytest.approx(24.83)  # 96 örtug equals 1 daler
    assert calculate_coin_silver_weight(0, "ortug") == 0


def test_skilling_and_ortug_negative_amount_raises_error() -> None:
    with pytest.raises(ValueError):
        calculate_coin_silver_weight(-1, "skilling")
    with pytest.raises(ValueError):
        calculate_coin_silver_weight(-1, "ortug")