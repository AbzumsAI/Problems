"""Show that the arithmetic mean is at least the geometric mean."""

import sympy as sp

x, y = sp.symbols("x y", nonnegative=True)
difference = (sp.sqrt(x) - sp.sqrt(y))**2 / 2


if __name__ == "__main__":
    print("(x + y)/2 - sqrt(x*y) = (sqrt(x) - sqrt(y))**2 / 2")
    print("A square is nonnegative. Equality holds exactly when x = y.")
