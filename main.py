"""Main entry point for the Silverguiden coin conversion application (Sprint 3)."""

from coins_1525.daler import daler_to_penningar, penningar_to_daler
from coins_1525.ferding import ferding_to_penningar, penningar_to_ferding
from coins_1525.fyrk import fyrk_to_penningar, penningar_to_fyrk
from coins_1525.mark import mark_to_penningar, penningar_to_mark
from coins_1525.ore import ore_to_penningar, penningar_to_ore
from coins_1525.ortug import ortug_to_penningar, penningar_to_ortug
from coins_1525.penning import penning_to_penningar, penningar_to_penning
from coins_1790.skilling import penningar_to_skilling, skilling_to_penningar
from silver_weight import calculate_silver_weight_from_daler
from valuation import calculate_collector_value, calculate_metal_value

# Map each coin (1525 & 1790) to its (to_penningar, from_penningar) functions.
CONVERTERS = {
    "penning": (penning_to_penningar, penningar_to_penning),
    "fyrk": (fyrk_to_penningar, penningar_to_fyrk),
    "ortug": (ortug_to_penningar, penningar_to_ortug),
    "skilling": (skilling_to_penningar, penningar_to_skilling),
    "ore": (ore_to_penningar, penningar_to_ore),
    "ferding": (ferding_to_penningar, penningar_to_ferding),
    "mark": (mark_to_penningar, penningar_to_mark),
    "daler": (daler_to_penningar, penningar_to_daler),
    "riksdaler": (daler_to_penningar, penningar_to_daler),
}


def convert_mixed(coins):
  """Sum a list of (amount, coin) pairs via penningar without rounding errors."""
  if len(coins) == 0:
    raise ValueError("No coins provided.")

  total_penningar = 0.0

  for (amount, coin) in coins:
    if amount < 0:
      raise ValueError("Amount cannot be negative.")

    # Normalize the text input so uppercase letters or extra spaces do not cause errors
    lowercase_coin = coin.lower()
    coin_name = lowercase_coin.strip()

    # Check if the coin name exists in our lookup table
    if coin_name not in CONVERTERS:
      raise ValueError(f"Unknown coin: '{coin}'")

    # Look up the pair of functions for this coin and pick the first one (to_penningar)
    coin_functions = CONVERTERS[coin_name]
    convert_to_penningar = coin_functions[0]

    # Convert the coin amount into penningar and add it to the total
    penningar = convert_to_penningar(amount)
    total_penningar = total_penningar + penningar

  # Convert total penningar back to all coins (excluding 'riksdaler' alias)
  results = {}

  for (name, coin_functions) in CONVERTERS.items():
    if name != "riksdaler":
      convert_from_penningar = coin_functions[1]
      results[name] = convert_from_penningar(total_penningar)

  return results


def split_coin_input(user_input):
  """Split text like '2 mark, 24 skilling' into a list of (amount, coin) pairs."""
  coins = []
  parts = user_input.split(",")

  for part in parts:
    words = part.strip().split()
    if len(words) != 2:
      raise ValueError(
          f"Invalid format: '{part.strip()}'. Use '<amount> <coin>'."
      )

    raw_amount = words[0].replace(",", ".")
    amount = float(raw_amount)
    coin = words[1]
    coins.append((amount, coin))

  return coins


def main():
  print("\n=== Silverguiden: 1525 & 1790 Myntomvandlare & Silvervikt ===\n")
  try:
    user_input = input(
        "Mata in mynt (t.ex. '24 skilling' eller '2 mark, 24 skilling'): "
    )
    raw_price = input("Ange dagens silverpris (kr/g): ")
    silver_price = float(raw_price.replace(",", "."))
    if silver_price < 0:
      raise ValueError("Silverpriset kan inte vara negativt.")

    mint_year = int(input("Ange myntets präglingsår: "))
    if mint_year < 0:
      raise ValueError("Präglingsåret kan inte vara negativt.")
    if mint_year > 2026:
      raise ValueError("Präglingsåret kan inte vara i framtiden.")
    
    coins = split_coin_input(user_input)
    results = convert_mixed(coins)

    print("\nTotala värdet i varje valör:")
    for (name, value) in results.items():
      print(f"  {round(value, 2):g} {name}")

    # Calculate and display total fine silver weight rounded to three decimals
    total_daler = results["daler"]
    silver_weight = calculate_silver_weight_from_daler(total_daler)
    print(f"\nTotal silvervikt: {silver_weight:.3f} g")

    # Calculate and display metal value, age addition, and total collector value
    metal_value = calculate_metal_value(silver_weight, silver_price)
    collector_value = calculate_collector_value(metal_value, mint_year)
    age_addition = collector_value - metal_value

    print(f"Silvervärde: {metal_value:.2f} kr")
    print(f"Ålderspåslag: {age_addition:.2f} kr")
    print(f"Totalt samlarvärde: {collector_value:.2f} kr")

  except ValueError as error:
    print(f"Error: {error}")


if __name__ == "__main__":
  main()