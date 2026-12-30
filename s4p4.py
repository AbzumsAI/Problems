"""Take both limits of abs(x - 2) / (x**2 + x - 6)."""

from sympy import limit, symbols

x = symbols("x", real=True)

# Cancel x - 2 separately on each side after factoring the denominator.
left = limit(-1 / (x + 3), x, 2, dir="-")
right = limit(1 / (x + 3), x, 2, dir="+")


if __name__ == "__main__":
    print(f"Left limit: {left}")
    print(f"Right limit: {right}")
    print("The two-sided limit does not exist.")
