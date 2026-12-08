"""Calculation of physical fine silver weight in grams for historical coins."""

SILVER_GRAMS_PER_DALER: float = 24.83

# Number of coins per 1 Daler/Riksdaler for all 8 denominations (1525 & 1790)
PARTS_PER_DALER: dict[str, int] = {
    "daler": 1,
    "riksdaler": 1,
    "mark": 4,
    "ferding": 16,
    "ore": 32,
    "skilling": 48,
    "ortug": 96,
    "fyrk": 128,
    "penning": 768,
}


def calculate_coin_silver_weight(amount: float, coin: str) -> float:
    """Calculate fine silver weight in grams for a given amount of a single coin."""
    if amount < 0:
        raise ValueError("Coin amount cannot be negative.")

    key = coin.lower().strip()
    if key not in PARTS_PER_DALER:
        raise ValueError(f"Unknown coin: '{coin}'")

    weight_per_coin = SILVER_GRAMS_PER_DALER / PARTS_PER_DALER[key]
    return amount * weight_per_coin


def calculate_silver_weight_from_daler(total_daler: float) -> float:
    """Calculate total fine silver weight in grams from a total value in Daler."""
    if total_daler < 0:
        raise ValueError("Daler amount cannot be negative.")

    return total_daler * SILVER_GRAMS_PER_DALER