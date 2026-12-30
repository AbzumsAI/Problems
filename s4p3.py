"""Take the one-sided limits of the sign function before comparing them."""

from sympy import limit, sign, symbols

x = symbols("x", real=True)
left = limit(sign(x), x, 0, dir="-")
right = limit(sign(x), x, 0, dir="+")


if __name__ == "__main__":
    print(f"Left limit: {left}")
    print(f"Right limit: {right}")
    print("The two-sided limit does not exist.")
