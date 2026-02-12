"""Disjoint Set Union (Union-Find)

Run:
    python c.py
"""

from __future__ import annotations

class DSU:
    def __init__(self, n: int) -> None:
        self.p = list(range(n))
        self.r = [0] * n

    def find(self, x: int) -> int:
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def union(self, a: int, b: int) -> bool:
        a = self.find(a)
        b = self.find(b)
        if a == b:
            return False
        if self.r[a] < self.r[b]:
            a, b = b, a
        self.p[b] = a
        if self.r[a] == self.r[b]:
            self.r[a] += 1
        return True


def main() -> None:
    d = DSU(5)
    d.union(0, 1)
    d.union(1, 2)
    print(d.find(0) == d.find(2))
    print(d.find(3) == d.find(4))


if __name__ == "__main__":
    main()
