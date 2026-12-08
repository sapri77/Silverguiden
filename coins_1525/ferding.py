PENNINGAR_PER_FERDING: int = 48


def ferding_to_penningar(amount: float) -> float:
    if amount <= 0:
        raise ValueError("Amount must be greater than 0")
    return amount * PENNINGAR_PER_FERDING


def penningar_to_ferding(amount: float) -> float:
    if amount <= 0:
        raise ValueError("Amount must be greater than 0")
    return amount / PENNINGAR_PER_FERDING


resultat = ferding_to_penningar(2.0)
print(resultat)  # 12.0

resultat = penningar_to_ferding(12.0)
print(resultat)  # 2.0
