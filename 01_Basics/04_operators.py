"""Operators

Run:
    python c.py
"""

from __future__ import annotations

def main() -> None:
    a, b = 17, 5
    print("a+b =", a + b)
    print("a-b =", a - b)
    print("a*b =", a * b)
    print("a/b =", a / b)      # float division
    print("a//b =", a // b)    # integer division
    print("a%b =", a % b)

    print("a>b:", a > b)
    print("a==b:", a == b)

    x = 10
    x += 3
    x *= 2
    print("x after += and *=:", x)


if __name__ == "__main__":
    main()
