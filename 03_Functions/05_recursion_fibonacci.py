"""Recursion: fibonacci (educational; exponential)

Run:
    python c.py
"""

from __future__ import annotations

def fib(n: int) -> int:
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


def main() -> None:
    print([fib(i) for i in range(10)])


if __name__ == "__main__":
    main()
