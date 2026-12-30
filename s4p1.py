"""Distinguish a function value from its limit at zero."""


def f(x: float) -> int:
    return 0 if x == 0 else 1


if __name__ == "__main__":
    print(f"f(0) = {f(0)}.")
    print("For every x != 0, f(x) = 1. Both one-sided limits are 1.")
    print("The limit at 0 is 1.")
