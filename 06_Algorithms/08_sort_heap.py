"""Heap sort

Run:
    python c.py
"""

from __future__ import annotations

def heap_sort(a: list[int]) -> None:
    n = len(a)

    def heapify(i: int, size: int) -> None:
        largest = i
        l = 2 * i + 1
        r = 2 * i + 2
        if l < size and a[l] > a[largest]:
            largest = l
        if r < size and a[r] > a[largest]:
            largest = r
        if largest != i:
            a[i], a[largest] = a[largest], a[i]
            heapify(largest, size)

    for i in range(n // 2 - 1, -1, -1):
        heapify(i, n)

    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        heapify(0, end)


def main() -> None:
    a = [12, 11, 13, 5, 6, 7]
    heap_sort(a)
    print(a)


if __name__ == "__main__":
    main()
