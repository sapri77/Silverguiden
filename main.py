"""Main entry point for the Silverguiden coin conversion application."""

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
    # "riksdaler": (daler_to_penningar, penningar_to_daler),
}


def convert_1525(amount: float, from_coin: str, to_coin: str) -> float:
  """Convert an amount between any two 1525 coin denominations via penningar."""
  from_key = from_coin.lower().strip()
  to_key = to_coin.lower().strip()

  if from_key not in CONVERTERS_1525:
    raise ValueError(f"Unknown denomination: {from_coin}")
  if to_key not in CONVERTERS_1525:
    raise ValueError(f"Unknown denomination: {to_coin}")

  # 1. Convert source denomination -> penningar
  to_penningar_fn = CONVERTERS_1525[from_key][0]
  penningar = to_penningar_fn(amount)

  # 2. Convert penningar -> target denomination
  from_penningar_fn = CONVERTERS_1525[to_key][1]
  return from_penningar_fn(penningar)


def main() -> None:
  """Run an interactive CLI menu for Iteration 1."""
  print("=== Silverguiden: 1525 Coin Converter ===")
  print("Available denominations: penning, fyrk, ortug, ore, ferding, mark, daler")

  try:
    amount = float(input("Enter amount: "))
    from_coin = input("Convert from: ")
    to_coin = input("Convert to: ")

    result = convert_1525(amount, from_coin, to_coin)
    print(f"\nResult: {amount} {from_coin} = {result:.2f} {to_coin}")
  except ValueError as error:
    print(f"\nError: {error}")


if __name__ == "__main__":
  main()