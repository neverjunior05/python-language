"""Fenwick Tree (BIT): prefix/range sums

Run:
    python c.py
"""

from __future__ import annotations

class BIT:
    def __init__(self, n: int) -> None:
        self.n = n
        self.bit = [0] * (n + 1)

    def add(self, idx: int, delta: int) -> None:  # idx is 0-based
        i = idx + 1
        while i <= self.n:
            self.bit[i] += delta
            i += i & -i

    def sum_prefix(self, idx: int) -> int:  # sum [0..idx]
        s = 0
        i = idx + 1
        while i > 0:
            s += self.bit[i]
            i -= i & -i
        return s

    def sum_range(self, l: int, r: int) -> int:
        if l > r:
            return 0
        return self.sum_prefix(r) - (self.sum_prefix(l - 1) if l else 0)


def main() -> None:
    a = [1, 2, 3, 4, 5]
    ft = BIT(len(a))
    for i, x in enumerate(a):
        ft.add(i, x)

    print(ft.sum_range(1, 3))  # 2+3+4 = 9
    ft.add(2, 7)               # a[2] += 7
    print(ft.sum_range(1, 3))  # 2+(3+7)+4 = 16


if __name__ == "__main__":
    main()
