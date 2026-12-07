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
  if amount < 0:
    raise ValueError("Amount cannot be negative.")

  from_key = from_coin.lower().strip()
  to_key = to_coin.lower().strip()

  if from_key not in CONVERTERS_1525:
    raise ValueError(f"Unknown denomination: '{from_coin}'")
  if to_key not in CONVERTERS_1525:
    raise ValueError(f"Unknown denomination: '{to_coin}'")

  penningar = CONVERTERS_1525[from_key][0](amount)
  return CONVERTERS_1525[to_key][1](penningar)


def convert_to_all_1525(amount: float, from_coin: str) -> dict[str, float]:
  """Convert an amount of a 1525 denomination into all seven denominations."""
  if amount < 0:
    raise ValueError("Amount cannot be negative.")

  from_key = from_coin.lower().strip()
  if from_key not in CONVERTERS_1525:
    raise ValueError(f"Unknown denomination: '{from_coin}'")

  penningar = CONVERTERS_1525[from_key][0](amount)

  # Exclude 'riksdaler' alias so 'daler' is not listed twice
  denominations = [
      "penning",
      "fyrk",
      "ortug",
      "ore",
      "ferding",
      "mark",
      "daler",
  ]
  return {
      denom: CONVERTERS_1525[denom][1](penningar) for denom in denominations
  }

def main() -> None:
  """Run an interactive CLI menu for Iteration 1."""
  print("=== Silverguiden: 1525 Coin Converter ===")
  print(
      "Denominations: penning, fyrk, ortug, ore, ferding, mark,"
      " daler/riksdaler"
  )

  while True:
    print("\n1. Convert between two denominations")
    print("2. Convert to all 1525 denominations")
    print("3. Exit")
    choice = input("Choose an option (1-3): ").strip()

    if choice == "3":
      print("Exiting Silverguiden.")
      break

    if choice not in {"1", "2"}:
      print("Invalid menu choice. Please enter 1, 2, or 3.")
      continue

    try:
      raw_amount = input("Enter amount: ").strip()
      amount = float(raw_amount)
      from_coin = input("Convert from: ")

      if choice == "1":
        to_coin = input("Convert to: ")
        result = convert_1525(amount, from_coin, to_coin)
        print(f"\nResult: {amount:g} {from_coin} = {result:g} {to_coin}")
      else:
        results = convert_to_all_1525(amount, from_coin)
        print(f"\n{amount:g} {from_coin} equals:")
        for denom, value in results.items():
          print(f"  - {value:g} {denom}")

    except ValueError as error:
      print(f"\nInput error: {error}")


if __name__ == "__main__":
  main()