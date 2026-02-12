"""Prefix sum

Run:
    python c.py
"""

from __future__ import annotations

def prefix_sums(a: list[int]) -> list[int]:
    pref = [0]
    for x in a:
        pref.append(pref[-1] + x)
    return pref


def range_sum(pref: list[int], l: int, r: int) -> int:
    return pref[r + 1] - pref[l]


def main() -> None:
    a = [2, 1, 3, 4, 1]
    pref = prefix_sums(a)
    print("sum(1..3) =", range_sum(pref, 1, 3))


if __name__ == "__main__":
    main()
