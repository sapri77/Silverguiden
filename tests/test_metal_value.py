import pytest
from valuation import calculate_metal_value

def test_calculate_metal_value() -> None:
    silver_weight = 24.83
    silver_price = 16.86

    metal_value = calculate_metal_value(
        silver_weight=silver_weight,
        silver_price=silver_price
    )

    assert round(metal_value, 2) == 418.63

    assert round(calculate_metal_value(0.776, silver_price), 2) == 13.08
    assert round(calculate_metal_value(0.517, silver_price), 2) == 8.72
    assert round(calculate_metal_value(2.5, 20.0), 2) == 50.0

def test_invalid_numeric_silver_price_raises_error() -> None:
    with pytest.raises(ValueError):
        calculate_metal_value(silver_weight=24.83, silver_price=-1.0)
    with pytest.raises(ValueError):
        calculate_metal_value(silver_weight=24.83, silver_price=float("nan"))
    with pytest.raises(ValueError):
        calculate_metal_value(silver_weight=24.83, silver_price=float("inf"))

def test_invalid_text_silver_price_raises_error() -> None:
    expected_errors = (TypeError, ValueError)
    with pytest.raises(expected_errors):
        calculate_metal_value(silver_weight=24.83, silver_price="abc")