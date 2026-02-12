"""Dunder methods (__add__, __str__)

Run:
    python c.py
"""

from __future__ import annotations

class Complex:
    def __init__(self, re: float, im: float) -> None:
        self.re = re
        self.im = im

    def __add__(self, other: "Complex") -> "Complex":
        return Complex(self.re + other.re, self.im + other.im)

    def __str__(self) -> str:
        sign = "+" if self.im >= 0 else ""
        return f"{self.re}{sign}{self.im}i"


def main() -> None:
    a = Complex(2, 3)
    b = Complex(4, -1)
    print(a + b)


if __name__ == "__main__":
    main()
