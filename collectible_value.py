from datetime import datetime

# First year each coin type was minted.
MINTED_YEARS = {
    "daler": 1525,
    "riksdaler": 1525,
    "mark": 1525,
    "ferding": 1525,
    "ore": 1525,
    "skilling": 1790,
    "ortug": 1525,
    "fyrk": 1525,
    "penning": 1525,
}

def calculate_collectible_value(silver_value_kr, coin):
    # Normalize the input so names can include spaces or capital letters.
    coin_name = coin.lower().strip()

    # Make sure the coin is in the list of known coin types.
    if coin_name not in MINTED_YEARS:
        raise ValueError(f"Unknown coin: '{coin}'")

     # Get the current year and calculate the coin type's age.
    age = int(datetime.now().striftime("%Y")) - MINTED_YEARS[coin_name]

    # Reject a minting year that is later than the current year.
    if age < 0:
        raise ValueError("Coin can not be produced later than current year.")

    # Add 10 kr per year to the silver value and return the result.
    raise silver_value_kr + age * 10
