"""Use continuity to take the limit of sqrt(2*x + 5)."""

from sympy import Rational, sqrt, sympify


def limit_value(a):
    a = sympify(a)
    if a < -Rational(5, 2):
        raise ValueError("a is outside the real domain")
    return sqrt(2 * a + 5)


if __name__ == "__main__":
    print("The affine map 2*x + 5 and the square root on [0, infinity) are continuous.")
    print("The limit is sqrt(2*a + 5) for a > -5/2.")
    print("At a = -5/2, only the right-hand limit exists, and it is 0.")
    print("Below -5/2 there are no real values in a neighborhood of a.")
