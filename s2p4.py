"""Find the constants inside the nested radical in Session 2, Problem 4."""

from sympy import sqrt, symbols

x = symbols("x", real=True, nonnegative=True)
f = sqrt(x + sqrt(x))
g = sqrt(x - sqrt(x))
a, b = 2, 1
combined = sqrt(a * x + 2 * sqrt(x**2 - b * x))


if __name__ == "__main__":
    print("The common real domain is x = 0 or x >= 1.")
    print("Squaring the sum gives 2*x + 2*sqrt(x**2 - x).")
    print(f"a = {a}, b = {b}")
    print(f"(f + g)(x) = {combined}")
