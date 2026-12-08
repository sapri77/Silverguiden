"""Main entry point for the Silverguiden coin conversion application (Sprint 2)."""

from coins_1525.daler import daler_to_penningar, penningar_to_daler
from coins_1525.ferding import ferding_to_penningar, penningar_to_ferding
from coins_1525.fyrk import fyrk_to_penningar, penningar_to_fyrk
from coins_1525.mark import mark_to_penningar, penningar_to_mark
from coins_1525.ore import ore_to_penningar, penningar_to_ore
from coins_1525.ortug import ortug_to_penningar, penningar_to_ortug
from coins_1525.penning import penning_to_penningar, penningar_to_penning
from coins_1790.skilling import penningar_to_skilling, skilling_to_penningar

# Map each coin (1525 & 1790) to its (to_penningar, from_penningar) functions.
# Note: Make sure coins_1790/skilling.py multiplies/divides by the exact integer 16
# (768 penningar / 48 skilling = 16) rather than rounding via 0.67 ore to avoid rounding errors.
CONVERTERS = {
    "penning": (penning_to_penningar, penningar_to_penning),
    "fyrk": (fyrk_to_penningar, penningar_to_fyrk),
    "ortug": (ortug_to_penningar, penningar_to_ortug),
    "ore": (ore_to_penningar, penningar_to_ore),
    "ferding": (ferding_to_penningar, penningar_to_ferding),
    "mark": (mark_to_penningar, penningar_to_mark),
    "daler": (daler_to_penningar, penningar_to_daler),
    "riksdaler": (daler_to_penningar, penningar_to_daler),
    "skilling": (skilling_to_penningar, penningar_to_skilling),
}


def convert_mixed(coins: list[tuple[float, str]]) -> dict[str, float]:
  """Sum a list of (amount, coin) pairs via penningar without rounding errors."""
  if not coins:
    raise ValueError("No coins provided.")

  total_penningar = 0.0

  for amount, coin in coins:
    if amount < 0:
      raise ValueError("Amount cannot be negative.")

    key = coin.lower().strip()
    if key not in CONVERTERS:
      raise ValueError(f"Unknown coin: '{coin}'")

    # Convert each coin to the exact shared base unit (penningar) and sum them up
    total_penningar += CONVERTERS[key][0](amount)

  # Convert total penningar back to all coins (excluding 'riksdaler' alias)
  return {
      name: fn_from(total_penningar)
      for name, (_, fn_from) in CONVERTERS.items()
      if name != "riksdaler"
  }


def parse_coin_input(raw_input: str) -> list[tuple[float, str]]:
  """Parse a comma-separated string like '2 mark, 24 skilling' into (amount, coin) pairs."""
  coins: list[tuple[float, str]] = []

  for part in raw_input.split(","):
    tokens = part.strip().split()
    if len(tokens) != 2:
      raise ValueError(
          f"Invalid format: '{part.strip()}'. Use '<amount> <coin>'."
      )

    amount = float(tokens[0])
    coin = tokens[1]
    coins.append((amount, coin))

  return coins


def main() -> None:
  try:
    raw = input("Enter coins (e.g. '24 skilling' or '2 mark, 24 skilling'): ")
    coins = parse_coin_input(raw)
    results = convert_mixed(coins)

    print("\nTotal value equals:")
    for name, value in results.items():
      print(f"  {value:g} {name}")

  except ValueError as error:
    print(f"Error: {error}")


if __name__ == "__main__":
  main()