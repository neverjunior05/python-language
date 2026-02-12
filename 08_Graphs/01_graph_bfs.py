"""Graph BFS (adj list)

Run:
    python c.py
"""

from __future__ import annotations

from collections import deque


def bfs(g: list[list[int]], s: int) -> list[int]:
    dist = [-1] * len(g)
    q: deque[int] = deque([s])
    dist[s] = 0
    while q:
        u = q.popleft()
        for v in g[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def main() -> None:
    n = 6
    g = [[] for _ in range(n)]
    edges = [(0, 1), (0, 2), (1, 3), (2, 4), (4, 5)]
    for u, v in edges:
        g[u].append(v)
        g[v].append(u)

    print(bfs(g, 0))


if __name__ == "__main__":
    main()
