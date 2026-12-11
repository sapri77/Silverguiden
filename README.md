# Silverguiden

## Getting Started (Virtual Environment)

To ensure everyone in the team uses the exact same package versions, set up a local `.venv` after cloning the repository.

### Windows (PowerShell / CMD)

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### Mac / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

> **Tip:** Once `(.venv)` appears on the left side of your terminal prompt, your virtual environment is active and ready to use.

## Project Structure

```text
silverguiden/
├── coins_1525/
│   ├── penning.py               # Base unit (1 penning)
│   ├── fyrk.py                  # 1/4 öre = 6 penningar
│   ├── ortug.py                 # 1/3 öre = 8 penningar
│   ├── ore.py                   # 24 penningar
│   ├── ferding.py               # 2 öre (1/4 mark) = 48 penningar
│   ├── mark.py                  # 8 öre = 192 penningar
│   └── daler.py                 # Daler / Riksdaler (4 mark / 32 öre) = 768 penningar
├── coins_1790/                  # 1790 coin system (1 Daler = 48 skilling)
│   └── skilling.py              # 1/48 daler = 2/3 öre = 16 penningar
├── tests/
│   ├── test_penning.py
│   ├── test_fyrk.py
│   ├── test_ortug.py
│   ├── test_ore.py
│   ├── test_ferding.py
│   ├── test_mark.py
│   ├── test_daler.py
│   ├── test_skilling.py
│   ├── test_silver_weight.py
│   ├── test_metal_value.py
│   └── test_collector_value.py
├── silver_weight.py             # Fine silver weight calculation (24.83 g per Daler)
├── valuation.py                 # Metal value & collector value (10 kr/year age addition)
└── main.py                      # Entry point combining coin conversion and valuation
```

## Usage

Run the application from the project root:

```bash
python3 main.py
```

Example output:

```text
Mata in mynt: 1 riksdaler
Ange dagens silverpris (kr/g): 16.86
Ange präglingsår: 1790

...
Total silvervikt: 24.830 g
Metallvärde: 418.63 kr
Ålderspåslag (236 år): 2360.00 kr
Totalt samlarvärde: 2778.63 kr
```

## Running Tests

Make sure your virtual environment (`.venv`) is active and run the tests from the project root directory (`Silverguiden/`):

```bash
# Run all unit tests
python3 -m pytest

# Run tests with detailed output
python3 -m pytest -v

# Run a specific test file (e.g., for Fyrk)
python3 -m pytest tests/test_fyrk.py
```

> **Note:** Always run `python3 -m pytest` from the root directory rather than executing test files directly (`python3 tests/...`) so that Python automatically adds the project root to its path and locates the `coins_1525` package.
