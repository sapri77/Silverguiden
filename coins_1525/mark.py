"""Conversion logic for the 1525 Mark coin denomination."""

PENNINGAR_PER_MARK: int = 192


def mark_to_penningar(amount: float) -> float:
    """Convert a given amount of Mark into Penningar."""
    if amount < 0:
        raise ValueError("Coin amount cannot be negative.")

    return amount * PENNINGAR_PER_MARK


def penningar_to_mark(penningar: float) -> float:
    """Convert a given amount of Penningar into Mark."""
    if penningar < 0:
        raise ValueError("Penningar amount cannot be negative.")

    return penningar / PENNINGAR_PER_MARK