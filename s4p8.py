"""Squeeze sin(x) between -abs(x) and abs(x) near zero."""

from sympy import Abs, limit, symbols

x = symbols("x", real=True)
lower = limit(-Abs(x), x, 0, dir="+-")
upper = limit(Abs(x), x, 0, dir="+-")


if __name__ == "__main__":
    print("The mean value theorem gives abs(sin(x)) <= abs(x).")
    print(f"The lower and upper bounds approach {lower} and {upper}.")
    print("The limit of sin(x) at 0 is 0.")
