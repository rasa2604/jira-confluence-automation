# Simple Python Calculator

A small command-line calculator using a `Calculator` class for arithmetic.

## Run

From this directory, run:

```bash
python main.py
```

Enter two numbers when prompted to see their sum, difference, and product.

## Multiply

`Calculator.multiply(a, b)` returns the product of two numbers:

```python
from calculator import Calculator

result = Calculator.multiply(3, 4)  # 12
```

## Divide

`Calculator.divide(a, b)` returns the quotient of two numbers. A zero divisor raises
`ZeroDivisionError`.

```python
from calculator import Calculator

result = Calculator.divide(6, 2)  # 3.0
```

The original module-level functions remain available for existing imports.
