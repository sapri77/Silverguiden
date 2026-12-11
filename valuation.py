import math


def calculate_metal_value(silver_weight, silver_price):
    """Calculate the current metal value in SEK from silver weight and price per gram."""
    if not math.isfinite(silver_weight) or silver_weight < 0:
        raise ValueError("Silver weight cannot be negative.")

    if not math.isfinite(silver_price) or silver_price < 0:
        raise ValueError("Silver price cannot be negative.")

    metal_value = silver_weight * silver_price
    return metal_value

def calculate_collector_value(metal_value, mint_year, current_year=2026):
    """Calculate the total collector value in SEK based on metal value and mint year."""
    if metal_value < 0:
        raise ValueError("Metal value cannot be negative.")

    if mint_year < 0 or mint_year > current_year:
        raise ValueError("Invalid mint year.")

    age = current_year - mint_year
    collector_value = (age * 10) + metal_value

    return collector_value
    