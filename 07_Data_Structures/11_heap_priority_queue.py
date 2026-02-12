"""Heap / Priority Queue using heapq

Run:
    python c.py
"""

from __future__ import annotations

import heapq


def main() -> None:
    a = [5, 1, 10, 3, 7]
    heapq.heapify(a)  # min-heap
    print("min:", heapq.heappop(a))
    heapq.heappush(a, 2)
    print("heap:", a)

    # max-heap (store negative)
    b = [-x for x in [5, 1, 10, 3, 7]]
    heapq.heapify(b)
    print("max:", -heapq.heappop(b))


if __name__ == "__main__":
    main()
