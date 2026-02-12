"""Insertion sort

Run:
    python c.py
"""

from __future__ import annotations

def insertion_sort(a: list[int]) -> None:
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key


def main() -> None:
    a = [12, 11, 13, 5, 6]
    insertion_sort(a)
    print(a)


if __name__ == "__main__":
    main()
