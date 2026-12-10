"""Tests for silver and collector-value calculations."""

import pytest

from valuation import calculate_collector_value, calculate_metal_value


def test_age_premium_for_1790_coin() -> None:
    # 2026 - 1790 = 236 years, and each year adds 10 kr.
    result = calculate_collector_value(0, mint_year=1790)

    assert result == pytest.approx(2360.00)


@pytest.mark.parametrize(
    ("mint_year", "current_year", "expected_premium"),
    [
        (2000, 2026, 260.00),
        (2020, 2026, 60.00),
        (2026, 2026, 0.00),
    ],
)
def test_age_premium_for_different_years(
    mint_year: int,
    current_year: int,
    expected_premium: float,
) -> None:
    result = calculate_collector_value(
        0,
        mint_year=mint_year,
        current_year=current_year,
    )

    assert result == pytest.approx(expected_premium)


def test_full_riksdaler_example() -> None:
    silver_weight = 24.83
    silver_price = 16.86

    metal_value = calculate_metal_value(silver_weight, silver_price)
    collector_value = calculate_collector_value(metal_value, mint_year=1790)

    assert metal_value == pytest.approx(418.63, abs=0.005)
    assert collector_value - metal_value == pytest.approx(2360.00)
    assert collector_value == pytest.approx(2778.63, abs=0.005)