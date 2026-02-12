"""List comprehensions

Run:
    python c.py
"""

from __future__ import annotations

def main() -> None:
    squares = [i * i for i in range(1, 11)]
    evens = [x for x in squares if x % 2 == 0]
    pairs = [(i, j) for i in range(3) for j in range(2)]

    print("squares:", squares)
    print("evens:", evens)
    print("pairs:", pairs)


if __name__ == "__main__":
    main()
