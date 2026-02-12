"""lambda, map, filter

Run:
    python c.py
"""

from __future__ import annotations

def main() -> None:
    a = [1, 2, 3, 4, 5]
    squares = list(map(lambda x: x * x, a))
    evens = list(filter(lambda x: x % 2 == 0, a))

    print("squares:", squares)
    print("evens:", evens)


if __name__ == "__main__":
    main()
