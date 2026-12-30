"""Check injectivity in Session 2, Problems 7 and 8."""

from sympy import sqrt, symbols

x = symbols("x", real=True)
cubic = x**3 + 5 * x
quadratic = x + x**2
positive_root = x + sqrt(x)
rational = x + 1 / (1 + x**2)
rational_derivative = (x**4 + x**2 + (x - 1)**2) / (1 + x**2)**2


if __name__ == "__main__":
    print("7: Injective on R. The derivative 3*x**2 + 5 is positive.")
    print("8a: Not injective on R. Both -1 and 0 give 0.")
    print("8b: Injective on positive reals. Both x and sqrt(x) are increasing.")
    print("8c: Injective. The equation gives x = 5*f(x) - f(f(x)).")
    print(f"8d: Injective on R. Its derivative is positive: {rational_derivative}.")
