"""Quick sort

Run:
    python c.py
"""

from __future__ import annotations

def quick_sort(a: list[int], lo: int, hi: int) -> None:
    if lo >= hi:
        return
    p = partition(a, lo, hi)
    quick_sort(a, lo, p - 1)
    quick_sort(a, p + 1, hi)


def partition(a: list[int], lo: int, hi: int) -> int:
    pivot = a[hi]
    i = lo - 1
    for j in range(lo, hi):
        if a[j] < pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[hi] = a[hi], a[i + 1]
    return i + 1


def main() -> None:
    a = [10, 80, 30, 90, 40, 50, 70]
    quick_sort(a, 0, len(a) - 1)
    print(a)


if __name__ == "__main__":
    main()
