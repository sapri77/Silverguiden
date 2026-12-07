PENNINGAR_PER_FERDING: int = 48


def ferding_till_penning(amount: float) -> float:
    if amount <= 0:
        raise ValueError("Amount must be greater than 0")
    return amount * PENNINGAR_PER_FERDING


def penning_till_ferding(amount: float) -> float:
    if amount <= 0:
        raise ValueError("Amount must be greater than 0")
    return amount / PENNINGAR_PER_FERDING


resultat = ferding_till_penning(2.0)
print(resultat)  # 12.0

resultat = penning_till_ferding(12.0)
print(resultat)  # 2.0
