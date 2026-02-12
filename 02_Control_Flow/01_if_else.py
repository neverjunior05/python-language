"""if / elif / else

Run:
    python c.py
"""

from __future__ import annotations

def sign(x: int) -> str:
    if x > 0:
        return "positive"
    if x < 0:
        return "negative"
    return "zero"


def main() -> None:
    for x in [5, 0, -7]:
        print(x, "is", sign(x))


if __name__ == "__main__":
    main()
