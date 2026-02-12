"""Input/Output (example parsing)

Run:
    python c.py
"""

from __future__ import annotations

def parse_ints(line: str) -> list[int]:
    return list(map(int, line.split()))


def main() -> None:
    # Example of how input() is commonly used in contests:
    # n = int(input().strip())
    # arr = list(map(int, input().split()))
    #
    # To keep this file non-interactive, we parse from a sample string.
    line = "10 20 30 40"
    arr = parse_ints(line)
    print("parsed:", arr)
    print("sum:", sum(arr))


if __name__ == "__main__":
    main()
