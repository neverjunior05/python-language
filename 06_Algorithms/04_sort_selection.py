"""Selection sort

Run:
    python c.py
"""

from __future__ import annotations

def selection_sort(a: list[int]) -> None:
    n = len(a)
    for i in range(n):
        m = i
        for j in range(i + 1, n):
            if a[j] < a[m]:
                m = j
        a[i], a[m] = a[m], a[i]


def main() -> None:
    a = [64, 25, 12, 22, 11]
    selection_sort(a)
    print(a)


if __name__ == "__main__":
    main()
