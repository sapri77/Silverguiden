"""Main entry point for the Silverguiden coin conversion application (Sprint 1)."""

#from coins_1525.daler import daler_to_penningar, penningar_to_daler
#from coins_1525.ferding import ferding_to_penningar, penningar_to_ferding
from coins_1525.fyrk import fyrk_to_penningar, penningar_to_fyrk
#from coins_1525.mark import mark_to_penningar, penningar_to_mark
#from coins_1525.ore import ore_to_penningar, penningar_to_ore
#from coins_1525.ortug import ortug_to_penningar, penningar_to_ortug
from coins_1525.penning import penning_to_penningar, penningar_to_penning

# Map each denomination to its conversion functions (to_penningar, from_penningar)
CONVERTERS_1525 = {
    "penning": (penning_to_penningar, penningar_to_penning),
    "fyrk": (fyrk_to_penningar, penningar_to_fyrk),
    # "ortug": (ortug_to_penningar, penningar_to_ortug),
    # "ore": (ore_to_penningar, penningar_to_ore),
    # "ferding": (ferding_to_penningar, penningar_to_ferding),
    # "mark": (mark_to_penningar, penningar_to_mark),
    # "daler": (daler_to_penningar, penningar_to_daler),
    # "riksdaler": (daler_to_penningar, penningar_to_daler), # Alias with the same value as Daler
}


def convert_1525(amount: float, coin: str) -> dict[str, float]:
  """Convert an amount of a 1525 coin to penningar and all other denominations."""
  if amount < 0:
    raise ValueError("Amount cannot be negative.")

  key = coin.lower().strip()
  if key not in CONVERTERS_1525:
    raise ValueError(f"Unknown denomination: '{coin}'")

  # 1. Convert input coin to the base unit (penningar)
  penningar = CONVERTERS_1525[key][0](amount)

  # 2. Convert penningar back to every denomination (excluding 'riksdaler' alias)
  return {
      name: fn_from(penningar)
      for name, (_, fn_from) in CONVERTERS_1525.items()
      if name != "riksdaler"
  }


def main() -> None:
  try:
    amount = float(input("Amount: "))
    coin = input("Denomination: ")

    results = convert_1525(amount, coin)

    print(f"\n{amount:g} {coin.strip()} equals:")
    for name, value in results.items():
      print(f"  {value:g} {name}")

  except ValueError as error:
    print(f"Error: {error}")


if __name__ == "__main__":
  main()