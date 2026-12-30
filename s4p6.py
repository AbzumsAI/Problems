"""Explain the infinite limit of 1/x**2 at zero."""

from sympy import limit, symbols

x = symbols("x", real=True)
left = limit(1 / x**2, x, 0, dir="-")
right = limit(1 / x**2, x, 0, dir="+")


if __name__ == "__main__":
    print(f"Left limit: {left}")
    print(f"Right limit: {right}")
    print("For M > 0, 0 < abs(x) < 1/sqrt(M) implies 1/x**2 > M.")
    print("The limit is positive infinity, not a finite real number.")
