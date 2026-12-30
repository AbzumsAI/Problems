"""Find the nonnegative solutions of the two equations in Problem 2."""

import sympy as sp

t = sp.symbols("t", nonnegative=True)
root_sum = 3 + t
root_difference = (6 - t) / root_sum

# The roots are nonnegative for all t >= 0 because 3 + t >= abs(root_difference).
a = ((root_sum + root_difference) / 2)**2
b = ((root_sum - root_difference) / 2)**2
c = t**2


if __name__ == "__main__":
    print("Let t = sqrt(c) be any nonnegative number.")
    print(f"a = {a}, b = {b}, c = {c}")
    print("There is no unique triple without another condition.")
