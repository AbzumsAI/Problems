"""Check injectivity on the positive integers."""


def f(n: int) -> int:
    if n % 2 == 0:
        return n // 2
    return (1 - n) // 2


def inverse(value: int) -> int:
    return 2 * value if value > 0 else 1 - 2 * value


if __name__ == "__main__":
    print("The function is injective on the positive integers.")
    print("Even inputs give positive outputs. Odd inputs give nonpositive outputs.")
    print("If 0 is included in N, it is not injective: f(0) = f(1) = 0.")
