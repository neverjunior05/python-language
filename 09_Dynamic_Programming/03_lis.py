"""LIS (Longest Increasing Subsequence) O(n log n)

Run:
    python c.py
"""

from __future__ import annotations

import bisect


def lis_length(a: list[int]) -> int:
    tails: list[int] = []
    for x in a:
        i = bisect.bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)


def main() -> None:
    a = [10, 9, 2, 5, 3, 7, 101, 18]
    print(lis_length(a))


if __name__ == "__main__":
    main()
