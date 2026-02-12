"""for loop

Run:
    python c.py
"""

from __future__ import annotations

def main() -> None:
    n = 7
    for i in range(1, 11):
        print(f"{n} x {i} = {n*i}")


if __name__ == "__main__":
    main()
