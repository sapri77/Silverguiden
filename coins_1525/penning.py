"""Conversion logic for the 1525 Penning coin denomination (base unit)."""

PENNINGAR_PER_PENNING: int = 1


def penning_to_penningar(amount: float) -> float:
  """Convert a given amount of Penning into Penningar (base unit)."""
  if amount < 0:
    raise ValueError("Coin amount cannot be negative.")
  return amount * PENNINGAR_PER_PENNING


def penningar_to_penning(penningar: float) -> float:
  """Convert a given amount of Penningar into Penning."""
  if penningar < 0:
    raise ValueError("Penningar amount cannot be negative.")
  return penningar / PENNINGAR_PER_PENNING