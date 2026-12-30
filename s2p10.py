"""Find the four inverses in Session 2, Problem 10."""

from sympy import log, symbols

x, y = symbols("x y", real=True)
functions = (
    (2 * x - 7, (y + 7) / 2, "all real y"),
    (2 / (x / 2 + 9), 4 / y - 18, "y != 0"),
    (2**(3 * x) - 4, log(y + 4) / (3 * log(2)), "y > -4"),
    ((3 * x - 2) / (2 * x + 7), (7 * y + 2) / (3 - 2 * y), "y != 3/2"),
)


if __name__ == "__main__":
    for name, (_, inverse, domain) in zip("fghk", functions):
        print(f"Inverse of {name}: {inverse} ({domain})")
