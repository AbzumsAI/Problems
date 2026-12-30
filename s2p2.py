"""Solve the relation x = y / sqrt(1 + y**2) for real y."""

from sympy import sqrt, symbols

x = symbols("x", real=True)

# The denominator is positive, so x and y have the same sign.
# Squaring gives y**2 = x**2 / (1 - x**2) on -1 < x < 1.
y = x / sqrt(1 - x**2)


if __name__ == "__main__":
    print(f"y = {y}")
    print("There is exactly one y for each x in (-1, 1), and none outside.")
