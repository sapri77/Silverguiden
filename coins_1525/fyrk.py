"""Conversion logic for the 1525 Fyrk coin denomination."""

PENNINGAR_PER_FYRK: int = 6


def fyrk_to_penningar(amount: float) -> float:
  """Convert a given amount of Fyrk into Penningar."""
  if amount < 0:
    raise ValueError("Coin amount cannot be negative.")
  return amount * PENNINGAR_PER_FYRK


def penningar_to_fyrk(penningar: float) -> float:
  """Convert a given amount of Penningar into Fyrk."""
  if penningar < 0:
    raise ValueError("Penningar amount cannot be negative.")
  return penningar / PENNINGAR_PER_FYRK