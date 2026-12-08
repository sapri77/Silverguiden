PENNINGAR_PER_ORTUG = 8


def ortug_to_penningar(amount: float) -> float:
    if amount < 0:
        raise ValueError("Coin amount cannot be negative.")
    return amount * PENNINGAR_PER_ORTUG


def penningar_to_ortug(penningar: float) -> float:
    if penningar < 0:
        raise ValueError("Penningar amount cannot be negative.")
    return penningar / PENNINGAR_PER_ORTUG