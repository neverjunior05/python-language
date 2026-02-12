"""Dijkstra shortest paths

Run:
    python c.py
"""

from __future__ import annotations

import heapq


def dijkstra(g: list[list[tuple[int, int]]], s: int) -> list[int]:
    INF = 10**18
    dist = [INF] * len(g)
    dist[s] = 0
    pq: list[tuple[int, int]] = [(0, s)]

    while pq:
        d, u = heapq.heappop(pq)
        if d != dist[u]:
            continue
        for v, w in g[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist


def main() -> None:
    n = 5
    g: list[list[tuple[int, int]]] = [[] for _ in range(n)]
    edges = [
        (0, 1, 4),
        (0, 2, 1),
        (2, 1, 2),
        (1, 3, 1),
        (2, 3, 5),
        (3, 4, 3),
    ]
    for u, v, w in edges:
        g[u].append((v, w))
        g[v].append((u, w))

    print(dijkstra(g, 0))


if __name__ == "__main__":
    main()
