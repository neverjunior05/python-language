"""Linear search

Run:
    python c.py
"""

from __future__ import annotations

def linear_search(a: list[int], key: int) -> int:
    for i, v in enumerate(a):
        if v == key:
            return i
    return -1


def main() -> None:
    a = [10, 40, 20, 90, 50]
    print(linear_search(a, 90))
    print(linear_search(a, 99))


if __name__ == "__main__":
    main()
