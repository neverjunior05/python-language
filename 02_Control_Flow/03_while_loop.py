"""while loop

Run:
    python c.py
"""

from __future__ import annotations

def sum_digits(x: int) -> int:
    s = 0
    while x > 0:
        s += x % 10
        x //= 10
    return s


def main() -> None:
    x = 98765
    print("sum_digits:", sum_digits(x))


if __name__ == "__main__":
    main()
