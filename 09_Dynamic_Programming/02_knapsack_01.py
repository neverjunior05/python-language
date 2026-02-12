"""0/1 Knapsack (DP)

Run:
    python c.py
"""

from __future__ import annotations

def knapsack_01(wt: list[int], val: list[int], W: int) -> int:
    dp = [0] * (W + 1)
    for i in range(len(wt)):
        for w in range(W, wt[i] - 1, -1):
            dp[w] = max(dp[w], dp[w - wt[i]] + val[i])
    return dp[W]


def main() -> None:
    wt = [2, 3, 4, 5]
    val = [3, 4, 5, 6]
    W = 5
    print(knapsack_01(wt, val, W))


if __name__ == "__main__":
    main()
