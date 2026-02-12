"""Two pointers (pair sum in sorted array)

Run:
    python c.py
"""

from __future__ import annotations

def pair_sum(a: list[int], target: int) -> tuple[int, int] | None:
    i, j = 0, len(a) - 1
    while i < j:
        s = a[i] + a[j]
        if s == target:
            return i, j
        if s < target:
            i += 1
        else:
            j -= 1
    return None


def main() -> None:
    a = [1, 2, 3, 4, 6, 8, 9]
    print(pair_sum(a, 10))  # indices


if __name__ == "__main__":
    main()
