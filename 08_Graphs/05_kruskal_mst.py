"""Kruskal MST

Run:
    python c.py
"""

from __future__ import annotations

class DSU:
    def __init__(self, n: int) -> None:
        self.p = list(range(n))
        self.r = [0] * n

    def find(self, x: int) -> int:
        if self.p[x] != x:
            self.p[x] = self.find(self.p[x])
        return self.p[x]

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


def kruskal(n: int, edges: list[tuple[int, int, int]]) -> tuple[int, list[tuple[int, int, int]]]:
    d = DSU(n)
    cost = 0
    mst: list[tuple[int, int, int]] = []
    edges_sorted = sorted(edges, key=lambda e: e[2])
    for u, v, w in edges_sorted:
        if d.union(u, v):
            cost += w
            mst.append((u, v, w))
    return cost, mst


def main() -> None:
    n = 4
    edges = [(0, 1, 10), (0, 2, 6), (0, 3, 5), (1, 3, 15), (2, 3, 4)]
    cost, mst = kruskal(n, edges)
    print("cost:", cost)
    print("mst:", mst)


if __name__ == "__main__":
    main()
