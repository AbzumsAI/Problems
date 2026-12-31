"""Verify the additive function on the natural numbers from Session 2."""


def solution(n: int) -> int:
    if not isinstance(n, int) or n < 0:
        raise ValueError("Use a natural number")
    return n


if __name__ == "__main__":
    print("f(1) = 1. If f(n) = n, then f(n + 1) = f(n) + f(1) = n + 1.")
    print("The only solution is f(n) = n. If 0 is in the domain, f(0) = 0.")
    print(f"For example, f(4) + f(7) = f(11) = {solution(11)}.")
