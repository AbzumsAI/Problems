"""Match the traffic rates at the joins in the Session 6 bonus problem."""

from fractions import Fraction


def before_eight(t: int | Fraction) -> Fraction:
    return 10 + 5 * t - Fraction(t**2, 2)


def after_sixteen(t: int | Fraction) -> Fraction:
    return Fraction(90 - 3 * t)


def middle_coefficients() -> tuple[Fraction, Fraction]:
    left, right = before_eight(8), after_sixteen(16)
    slope = (right - left) / 8
    return left - 8 * slope, slope


if __name__ == "__main__":
    a, b = middle_coefficients()
    print(f"a = {a}, b = {b}")
    print(f"R(8) = {a + 8 * b}, R(16) = {a + 16 * b} vehicles per minute.")
    print("A jump means the rate just before and just after a time does not agree.")
    print("At noon the model gives 30. A jump from 60 to 80 should be flagged as a sensor fault.")
