"""Find the left-hand limit of x * floor(1/x) at zero."""

from math import floor


def expression(x: float) -> float:
    return x * floor(1 / x)


if __name__ == "__main__":
    print("For x < 0, floor(1/x) <= 1/x < floor(1/x) + 1.")
    print("Multiplication by x reverses the inequalities: 1 <= x*floor(1/x) < 1 - x.")
    print("Both bounds approach 1. The left-hand limit is 1.")
