"""Variables & Types

Run:
    python c.py
"""

from __future__ import annotations

def main() -> None:
    a: int = 10
    b: float = 3.14
    s: str = "python"
    ok: bool = True
    lst: list[int] = [1, 2, 3]
    d: dict[str, int] = {"alice": 1, "bob": 2}

    print("int:", a)
    print("float:", b)
    print("str:", s)
    print("bool:", ok)
    print("list:", lst)
    print("dict:", d)


if __name__ == "__main__":
    main()
