# Python Academic Labs

Two university exercises in numerical computing and software testing.

- `false_position.py` demonstrates the false-position method on the interval [0, 1] for the polynomial 4x⁴ − 9x² + 1. It prints each iteration and its estimated percentage error.
- `test_porcentaje.py` calculates percentages and tests ordinary inputs, a zero part, and a zero total.

With Python 3 installed:

```sh
python -m pip install -r requirements-dev.txt
python -m pytest
python false_position.py
```
