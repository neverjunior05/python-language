"""DP Fibonacci (iterative)

Run:
    python c.py
"""

from __future__ import annotations

def fib(n: int) -> int:
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def main() -> None:
    print([fib(i) for i in range(15)])


if __name__ == "__main__":
    main()
