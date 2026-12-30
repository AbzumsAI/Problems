"""Find all solutions of x*f(x) - y*f(y) = (x - y)*f(x + y)."""

from sympy import symbols

x, a, b = symbols("x a b", real=True)
solution = a * x + b


if __name__ == "__main__":
    print("Subtract f(0) and call the new function F.")
    print("Taking y = -x gives F(-x) = -F(x).")
    print("Compare the equations at (x, y) and (x, -y).")
    print("With u = x + y and v = x - y, this gives v*F(u) = u*F(v).")
    print(f"Set v = 1. All solutions are f(x) = {solution}.")
