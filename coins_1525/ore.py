"""Conversion logic for the 1525 Öre coin denomination."""

PENNINGAR_PER_ORE: int = 24


def ore_to_penningar(amount: float) -> float:
    """Convert a given amount of Öre into Penningar."""
    if amount < 0:
        raise ValueError("Coin amount cannot be negative.")
    return amount * PENNINGAR_PER_ORE


def penningar_to_ore(penningar: float) -> float:
    """Convert a given amount of Penningar into Öre."""
    if penningar < 0:
        raise ValueError("Penningar amount cannot be negative.")
    return penningar / PENNINGAR_PER_ORE
