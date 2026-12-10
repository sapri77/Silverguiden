"""Unit tests for silver weight calculations."""

import pytest
from main import convert_mixed
from silver_weight import calculate_coin_silver_weight, calculate_silver_weight_from_daler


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


# --- Sprint 3 (#14): Daler and Mark ---


def test_daler_silver_weight() -> None:
    assert calculate_coin_silver_weight(1, "daler") == pytest.approx(24.83)
    assert calculate_coin_silver_weight(2, "daler") == pytest.approx(49.66)
    assert calculate_coin_silver_weight(0, "daler") == 0


def test_riksdaler_has_same_silver_weight_as_daler() -> None:
    assert calculate_coin_silver_weight(1, "riksdaler") == calculate_coin_silver_weight(1, "daler")


def test_mark_silver_weight() -> None:
    assert calculate_coin_silver_weight(1, "mark") == pytest.approx(6.208, abs=0.001)
    assert calculate_coin_silver_weight(4, "mark") == pytest.approx(24.83)  # 4 mark equals 1 daler
    assert calculate_coin_silver_weight(0, "mark") == 0


def test_daler_and_mark_negative_amount_raises_error() -> None:
    with pytest.raises(ValueError):
        calculate_coin_silver_weight(-1, "daler")
    with pytest.raises(ValueError):
        calculate_coin_silver_weight(-1, "mark")


# --- Sprint 3 (#17): Fyrk and Penning ---


def test_fyrk_silver_weight() -> None:
    assert calculate_coin_silver_weight(1, "fyrk") == pytest.approx(0.194, abs=0.001)
    assert calculate_coin_silver_weight(128, "fyrk") == pytest.approx(24.83)  # 128 fyrk equals 1 daler
    assert calculate_coin_silver_weight(0, "fyrk") == 0


def test_penning_silver_weight() -> None:
    assert calculate_coin_silver_weight(1, "penning") == pytest.approx(0.032, abs=0.001)
    assert calculate_coin_silver_weight(768, "penning") == pytest.approx(24.83)  # 768 penningar equals 1 daler
    assert calculate_coin_silver_weight(0, "penning") == 0


def test_fyrk_and_penning_negative_amount_raises_error() -> None:
    with pytest.raises(ValueError):
        calculate_coin_silver_weight(-1, "fyrk")
    with pytest.raises(ValueError):
        calculate_coin_silver_weight(-1, "penning")


def test_unknown_coin_raises_error() -> None:
    with pytest.raises(ValueError):
        calculate_coin_silver_weight(1, "krona")


# --- Sprint 3 (#20): silver weight for several coins at once ---


def total_silver_weight(coins: list[tuple[float, str]]) -> float:
    """Sum the silver weight in grams for a list of (amount, coin) pairs."""
    return sum(calculate_coin_silver_weight(amount, coin) for (amount, coin) in coins)


def test_mixed_coins_silver_weight_three_decimals() -> None:
    # 1 mark (6.2075 g) + 1 öre (0.7759 g) = 6.9834 g
    assert round(total_silver_weight([(1, "mark"), (1, "ore")]), 3) == 6.983
    # 1 daler (24.83 g) + 1 penning (0.0323 g) = 24.8623 g
    assert round(total_silver_weight([(1, "daler"), (1, "penning")]), 3) == 24.862
    # 3 öre + 5 skilling + 10 penning = 2.3278 + 2.5865 + 0.3233 = 5.2376 g
    assert round(total_silver_weight([(3, "ore"), (5, "skilling"), (10, "penning")]), 3) == 5.238


def test_mixed_1525_and_1790_coins_equal_one_daler() -> None:
    # 2 mark + 24 skilling = 1 daler, so the total weight is exactly 24.830 g
    assert round(total_silver_weight([(2, "mark"), (24, "skilling")]), 3) == 24.830


def test_mixed_coins_silver_weight_via_main() -> None:
    # Same path as the application: convert_mixed -> daler -> silver weight
    results = convert_mixed([(1, "mark"), (1, "ore")])
    assert round(calculate_silver_weight_from_daler(results["daler"]), 3) == 6.983

    results = convert_mixed([(2, "mark"), (24, "skilling")])
    assert round(calculate_silver_weight_from_daler(results["daler"]), 3) == 24.830