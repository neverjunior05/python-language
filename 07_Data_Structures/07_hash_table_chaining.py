"""Hash Table (separate chaining)

Run:
    python c.py
"""

from __future__ import annotations

class HashTable:
    def __init__(self, m: int = 11) -> None:
        self.m = m
        self.buckets: list[list[int]] = [[] for _ in range(m)]

    def _h(self, x: int) -> int:
        return x % self.m

    def insert(self, x: int) -> None:
        b = self.buckets[self._h(x)]
        if x not in b:
            b.append(x)

    def contains(self, x: int) -> bool:
        return x in self.buckets[self._h(x)]

    def __repr__(self) -> str:
        lines = []
        for i, b in enumerate(self.buckets):
            lines.append(f"{i}: {b}")
        return "\n".join(lines)


def main() -> None:
    ht = HashTable()
    for x in [10, 21, 32, 43, 54, 65, 76]:
        ht.insert(x)
    print(ht)
    print("contains 43:", ht.contains(43))
    print("contains 99:", ht.contains(99))


if __name__ == "__main__":
    main()
