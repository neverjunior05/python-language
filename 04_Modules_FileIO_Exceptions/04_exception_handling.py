"""Exception handling

Run:
    python c.py
"""

from __future__ import annotations

def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("b must not be 0")
    return a / b


def main() -> None:
    try:
        print(divide(10, 2))
        print(divide(10, 0))
    except ZeroDivisionError as e:
        print("Caught:", e)
    finally:
        print("done")


if __name__ == "__main__":
    main()
