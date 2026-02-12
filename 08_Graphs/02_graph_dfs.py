"""Graph DFS (adj list)

Run:
    python c.py
"""

from __future__ import annotations

def dfs(g: list[list[int]], s: int) -> list[int]:
    vis = [False] * len(g)
    order: list[int] = []

    def go(u: int) -> None:
        vis[u] = True
        order.append(u)
        for v in g[u]:
            if not vis[v]:
                go(v)

    go(s)
    return order


def main() -> None:
    n = 6
    g = [[] for _ in range(n)]
    edges = [(0, 1), (0, 2), (1, 3), (2, 4), (4, 5)]
    for u, v in edges:
        g[u].append(v)
        g[v].append(u)

    print(dfs(g, 0))


if __name__ == "__main__":
    main()
