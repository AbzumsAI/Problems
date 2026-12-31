"""Check the Session 3 functional equation after shifting by 1."""

from sympy import expand, symbols

x, y = symbols("x y", real=True)
solution = x + 1


def equation_residual():
    return expand(solution.subs(x, x * y) - (
        solution * solution.subs(x, y) - solution.subs(x, x + y) + 1
    ))


if __name__ == "__main__":
    print("Putting y = 1 gives f(x + 1) = f(x) + 1.")
    print("For g = f - 1 the equation becomes g(x*y) + g(x+y) = g(x)*g(y) + g(x) + g(y).")
    print("Compare the equation at x and x + 1 to get g(x*y+y) = g(x*y) + g(y).")
    print("Then g is additive and multiplicative. Squares force g to be increasing, so g(x) = x.")
    print(f"The only solution is f(x) = {solution}. Substitution leaves {equation_residual()}.")
