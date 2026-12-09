PENNINGAR_PER_FERDING: int = 48


def ferding_to_penningar(amount: float) -> float:
    if amount < 0:
        raise ValueError("Amount cannot be negative")
    return amount * PENNINGAR_PER_FERDING


def penningar_to_ferding(amount: float) -> float:
    if amount < 0:
        raise ValueError("Amount cannot be negative")
    return amount / PENNINGAR_PER_FERDING

