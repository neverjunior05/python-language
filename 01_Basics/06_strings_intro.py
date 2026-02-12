"""Strings Intro

Run:
    python c.py
"""

from __future__ import annotations

def main() -> None:
    s = "hello"
    t = "world"

    print("s:", s)
    print("t:", t)
    print("concat:", s + " " + t)
    print("length:", len(s))
    print("upper:", s.upper())
    print("slice s[1:4]:", s[1:4])
    print("reverse:", s[::-1])


if __name__ == "__main__":
    main()
