"""Binary search

Run:
    python c.py
"""

from __future__ import annotations

def binary_search(a: list[int], key: int) -> int:
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == key:
            return mid
        if a[mid] < key:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def main() -> None:
    a = [1, 3, 5, 7, 9, 11]
    print(binary_search(a, 7))
    print(binary_search(a, 2))


if __name__ == "__main__":
    main()
