"""Inheritance

Run:
    python c.py
"""

from __future__ import annotations

class Animal:
    def eat(self) -> None:
        print("Eating")


class Dog(Animal):
    def bark(self) -> None:
        print("Bark")


def main() -> None:
    d = Dog()
    d.eat()
    d.bark()


if __name__ == "__main__":
    main()
