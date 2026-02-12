"""Segment Tree: range sum + point update

Run:
    python c.py
"""

from __future__ import annotations

class SegTree:
    def __init__(self, a: list[int]) -> None:
        self.n = len(a)
        self.st = [0] * (4 * self.n)
        self._build(1, 0, self.n - 1, a)

    def _build(self, p: int, l: int, r: int, a: list[int]) -> None:
        if l == r:
            self.st[p] = a[l]
            return
        m = (l + r) // 2
        self._build(p * 2, l, m, a)
        self._build(p * 2 + 1, m + 1, r, a)
        self.st[p] = self.st[p * 2] + self.st[p * 2 + 1]

    def update(self, idx: int, val: int) -> None:
        self._update(1, 0, self.n - 1, idx, val)

    def _update(self, p: int, l: int, r: int, idx: int, val: int) -> None:
        if l == r:
            self.st[p] = val
            return
        m = (l + r) // 2
        if idx <= m:
            self._update(p * 2, l, m, idx, val)
        else:
            self._update(p * 2 + 1, m + 1, r, idx, val)
        self.st[p] = self.st[p * 2] + self.st[p * 2 + 1]

    def query(self, i: int, j: int) -> int:
        return self._query(1, 0, self.n - 1, i, j)

    def _query(self, p: int, l: int, r: int, i: int, j: int) -> int:
        if j < l or r < i:
            return 0
        if i <= l and r <= j:
            return self.st[p]
        m = (l + r) // 2
        return self._query(p * 2, l, m, i, j) + self._query(p * 2 + 1, m + 1, r, i, j)


def main() -> None:
    a = [1, 2, 3, 4, 5]
    st = SegTree(a)
    print(st.query(1, 3))  # 2+3+4 = 9
    st.update(2, 10)       # a[2] = 10
    print(st.query(1, 3))  # 2+10+4 = 16


if __name__ == "__main__":
    main()
