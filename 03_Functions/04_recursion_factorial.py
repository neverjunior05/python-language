"""Recursion: factorial

Run:
    python c.py
"""

from __future__ import annotations

def fact(n: int) -> int:
    if n <= 1:
        return 1
    return n * fact(n - 1)


def main() -> None:
    print("fact(10) =", fact(10))


if __name__ == "__main__":
    main()
