"""Calculation of physical fine silver weight in grams for all 8 coins."""

SILVER_GRAMS_PER_DALER = 24.83

# Number of coins per 1 Daler/Riksdaler for all 8 denominations
PARTS_PER_DALER = {
    "daler": 1,
    "riksdaler": 1,
    "mark": 4,
    "ferding": 16,
    "ore": 32,
    "skilling": 48,
    "ortug": 96,
    "fyrk": 128,
    "penning": 768,
}


def calculate_coin_silver_weight(amount, coin):
  """Calculate fine silver weight in grams for a given amount of a coin."""
  if amount < 0:
    raise ValueError("Coin amount cannot be negative.")

  # Clean up the text input so uppercase letters or extra spaces do not cause errors
  lowercase_coin = coin.lower()
  coin_name = lowercase_coin.strip()

  # Check if the coin name exists in our lookup table
  if coin_name not in PARTS_PER_DALER:
    raise ValueError(f"Unknown coin: '{coin}'")

  # Look up how many of this coin equal 1 Daler, then calculate the weight
  parts_per_daler = PARTS_PER_DALER[coin_name]
  weight_per_coin = SILVER_GRAMS_PER_DALER / parts_per_daler
  total_weight = amount * weight_per_coin

  return total_weight


def calculate_silver_weight_from_daler(total_daler):
  """Calculate total fine silver weight in grams from a total value in Daler."""
  if total_daler < 0:
    raise ValueError("Daler amount cannot be negative.")

  total_weight = total_daler * SILVER_GRAMS_PER_DALER
  return total_weight