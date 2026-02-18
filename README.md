# Shopping Cart

Version: 5113b52715be4c01a8f6db83d38b8d75ee924c88

## Requirements

- Python 3.10+
- pip

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Or using Make:

```bash
make install
```

## Running the Tests

```bash
make test
```

Or directly with pytest:

```bash
pytest tests/ -v --cov=cart --cov-report=term-missing
```

## Project Structure

```
.
├── cart/
│   ├── __init__.py
│   ├── product.py          # Product model
│   └── shopping_cart.py    # ShoppingCart and CartItem
├── tests/
│   ├── __init__.py
│   └── test_shopping_cart.py
├── Makefile
├── requirements.txt
└── README.md
```

## Notes

- All monetary totals are rounded to 2 decimal places using round-half-up rounding.
- Tax rate is expressed as a percentage (e.g. `12.5` for 12.5%).
- No tax is applied by default (`tax_rate=0`).
