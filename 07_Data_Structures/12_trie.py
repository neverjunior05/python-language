"""Trie (a-z lowercase)

Run:
    python c.py
"""

from __future__ import annotations

class Trie:
    def __init__(self) -> None:
        self.next: list[list[int]] = [[-1] * 26]
        self.end: list[bool] = [False]

    def insert(self, s: str) -> None:
        v = 0
        for ch in s:
            c = ord(ch) - ord("a")
            if not (0 <= c < 26):
                raise ValueError("only a-z")
            if self.next[v][c] == -1:
                self.next[v][c] = len(self.next)
                self.next.append([-1] * 26)
                self.end.append(False)
            v = self.next[v][c]
        self.end[v] = True

    def search(self, s: str) -> bool:
        v = 0
        for ch in s:
            c = ord(ch) - ord("a")
            if not (0 <= c < 26):
                return False
            nxt = self.next[v][c]
            if nxt == -1:
                return False
            v = nxt
        return self.end[v]


def main() -> None:
    tr = Trie()
    tr.insert("cat")
    tr.insert("cap")
    print(tr.search("cat"))
    print(tr.search("can"))


if __name__ == "__main__":
    main()
