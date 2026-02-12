"""Function basics

Run:
    python c.py
"""

from __future__ import annotations

def add(a: int, b: int) -> int:
    return a + b


def main() -> None:
    print("add(10, 20) =", add(10, 20))


if __name__ == "__main__":
    main()
