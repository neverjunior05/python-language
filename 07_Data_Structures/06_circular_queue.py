"""Circular Queue

Run:
    python c.py
"""

from __future__ import annotations

class CircularQueue:
    def __init__(self, capacity: int) -> None:
        self.a = [None] * capacity
        self.cap = capacity
        self.front = 0
        self.rear = 0
        self.count = 0

    def empty(self) -> bool:
        return self.count == 0

    def full(self) -> bool:
        return self.count == self.cap

    def enqueue(self, x: int) -> None:
        if self.full():
            raise RuntimeError("full")
        self.a[self.rear] = x
        self.rear = (self.rear + 1) % self.cap
        self.count += 1

    def dequeue(self) -> int:
        if self.empty():
            raise RuntimeError("empty")
        x = self.a[self.front]
        self.a[self.front] = None
        self.front = (self.front + 1) % self.cap
        self.count -= 1
        assert x is not None
        return x


def main() -> None:
    q = CircularQueue(3)
    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)
    print(q.dequeue())
    q.enqueue(40)
    while not q.empty():
        print(q.dequeue())


if __name__ == "__main__":
    main()
