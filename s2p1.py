"""Find f(-1) when f(4*x + 1) + 2*f(3) = 2*x + 5."""

from fractions import Fraction


def f(value: int | Fraction) -> Fraction:
    # At x = 1/2, the equation gives 3*f(3) = 6.
    f_at_three = 2
    x = (Fraction(value) - 1) / 4
    return 2 * x + 5 - 2 * f_at_three


if __name__ == "__main__":
    print(f"f(-1) = {f(-1)}")
