"""Conversion logic for the 1525 Daler / Riksdaler coin denomination."""

PENNINGAR_PER_DALER: int = 768


def daler_to_penningar(amount: float) -> float:
    """Convert a given amount of Daler into Penningar."""
    if amount < 0:
        raise ValueError("Coin amount cannot be negative.")
    return amount * PENNINGAR_PER_DALER


def penningar_to_daler(penningar: float) -> float:
    """Convert a given amount of Penningar into Daler."""
    if penningar < 0:
        raise ValueError("Penningar amount cannot be negative.")
    return penningar / PENNINGAR_PER_DALER