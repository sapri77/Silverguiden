# Silverguiden

## Project Structure

```text
silverguiden/
├── coins_1525/
│   ├── __init__.py
│   ├── penning.py         # Base unit (1 penning)
│   ├── fyrk.py            # 1/4 öre = 6 penningar
│   ├── ortug.py           # 1/3 öre = 8 penningar
│   ├── ore.py             # 24 penningar
│   ├── ferding.py         # 2 öre (1/4 mark) = 48 penningar
│   ├── mark.py            # 8 öre = 192 penningar
│   └── daler.py           # Daler / Riksdaler (4 mark / 32 öre) = 768 penningar
├── coins_1790/            # Prepared for Iteration 2 (1 Daler = 48 skilling)
│   ├── __init__.py
│   └── skilling.py        # 1/48 daler = 2/3 öre = 16 penningar
├── tests/
│   ├── test_penning.py
│   ├── test_fyrk.py
│   ├── test_ortug.py
│   ├── test_ore.py
│   ├── test_ferding.py
│   ├── test_mark.py
│   ├── test_daler.py
│   └── test_skilling.py
└── main.py                # Entry point combining all coin modules
```
