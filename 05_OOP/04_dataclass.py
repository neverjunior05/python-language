"""dataclass

Run:
    python c.py
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Point:
    x: int
    y: int


def main() -> None:
    p = Point(3, 4)
    print(p)
    print("x+y =", p.x + p.y)


if __name__ == "__main__":
    main()
