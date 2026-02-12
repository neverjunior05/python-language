"""Bubble sort

Run:
    python c.py
"""

from __future__ import annotations

def bubble_sort(a: list[int]) -> None:
    n = len(a)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break


def main() -> None:
    a = [5, 1, 4, 2, 8]
    bubble_sort(a)
    print(a)


if __name__ == "__main__":
    main()
