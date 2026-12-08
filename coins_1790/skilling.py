PENNINGAR_PER_SKILLING = 16


def skilling_to_penningar(amount: float) -> float:
    if amount < 0:
        raise ValueError("Coin amount cannot be negative.")
    return amount * PENNINGAR_PER_SKILLING


def penningar_to_skilling(penningar: float) -> float:
    if penningar < 0:
        raise ValueError("Penningar amount cannot be negative.")
    return penningar / PENNINGAR_PER_SKILLING