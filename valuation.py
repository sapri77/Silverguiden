def calculate_metal_value(silver_weight, silver_price):
    """Calculate the current metal value in SEK from silver weight and silver price per gram."""
    if silver_weight < 0:
        raise ValueError("Silver weight cannot be negative.")

    if silver_price < 0:
        raise ValueError("Silver price cannot be negative.")

    metal_value = silver_weight * silver_price
    return metal_value