"""Deque using collections.deque

Run:
    python c.py
"""

from __future__ import annotations

from collections import deque


def main() -> None:
    d = deque()
    d.append(2)
    d.appendleft(1)
    d.append(3)
    print(list(d))
    print("popleft:", d.popleft())
    print("pop:", d.pop())
    print(list(d))


if __name__ == "__main__":
    main()
