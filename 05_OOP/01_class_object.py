"""Class & object

Run:
    python c.py
"""

from __future__ import annotations

class Student:
    def __init__(self, name: str, roll: int) -> None:
        self.name = name
        self.roll = roll

    def __repr__(self) -> str:
        return f"Student(name={self.name!r}, roll={self.roll})"


def main() -> None:
    s = Student("Alice", 101)
    print(s)


if __name__ == "__main__":
    main()
