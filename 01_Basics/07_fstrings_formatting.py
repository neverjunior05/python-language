"""f-strings & formatting

Run:
    python c.py
"""

from __future__ import annotations

def main() -> None:
    name = "Alice"
    score = 93.4567

    print(f"{name} score = {score:.2f}")
    print(f"Binary of 13 = {13:b}")
    print(f"Padding number: {42:06d}")


if __name__ == "__main__":
    main()
