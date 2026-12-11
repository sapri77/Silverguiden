def calculate_metal_value(silver_weight, silver_price):
    """Calculate the current metal value in SEK from silver weight and silver price per gram."""
    if silver_weight < 0:
        raise ValueError("Silver weight cannot be negative.")

    if silver_price < 0:
        raise ValueError("Silver price cannot be negative.")

    metal_value = silver_weight * silver_price
    return metal_value

def calculate_collector_value(metal_value, mint_year, current_year=2026):
    """Calculate the collector value based on the metal value and mint year."""
    if metal_value < 0:
        raise ValueError("Metal value cannot be negative.")

    if mint_year > current_year:
        raise ValueError("Mint year cannot be in the future.")
    
    if mint_year < 0:
        raise ValueError("Mint year cannot be negative.")

    current_year = 2026

    collector_value = (current_year - mint_year) * 10 + metal_value

    return collector_value
    