"""Type Casting

Run:
    python c.py
"""

from __future__ import annotations

def main() -> None:
    a, b = 10, 3
    r1 = a / b          # float division
    r2 = float(a) / b   # explicit cast (same result here)
    r3 = int(r1)        # cast float to int (truncates)

    print("a/b =", r1)
    print("float(a)/b =", r2)
    print("int(a/b) =", r3)

    s = "123"
    n = int(s)
    print("int('123') =", n)


if __name__ == "__main__":
    main()
