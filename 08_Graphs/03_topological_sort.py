"""Topological sort (Kahn's algorithm)

Run:
    python c.py
"""

from __future__ import annotations

from collections import deque


def topo_sort(n: int, edges: list[tuple[int, int]]) -> list[int] | None:
    g = [[] for _ in range(n)]
    indeg = [0] * n
    for u, v in edges:
        g[u].append(v)
        indeg[v] += 1

    q: deque[int] = deque([i for i in range(n) if indeg[i] == 0])
    order: list[int] = []

    while q:
        u = q.popleft()
        order.append(u)
        for v in g[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)

    return order if len(order) == n else None


def main() -> None:
    n = 6
    edges = [(5, 2), (5, 0), (4, 0), (4, 1), (2, 3), (3, 1)]
    print(topo_sort(n, edges))


if __name__ == "__main__":
    main()
