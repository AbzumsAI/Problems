"""Find the possible real sums in the Session 1 bonus."""

from sympy import cancel, factor, solve, symbols

s, p = symbols("s p", real=True)
cube_sum = s**3 - 3 * p * s
fifth_sum = s**5 - 5 * p * s**3 + 5 * p**2 * s
nonzero_product = (s**2 - 1) / 3
constraint = factor(cancel((fifth_sum - s).subs(p, nonzero_product) / s))


def possible_sums():
    return tuple(sorted({0, *solve(constraint, s)}))


if __name__ == "__main__":
    print(f"For x + y = s and x*y = p, the cubic sum is {cube_sum}.")
    print(f"For s != 0, the cubic equality gives p = {nonzero_product}.")
    print(f"For nonzero s the remaining constraint is {constraint} = 0.")
    print("Possible sums:", *possible_sums())
