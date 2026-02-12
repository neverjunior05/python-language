"""Queue (FIFO) using circular array

Run:
    python c.py
"""

from __future__ import annotations

class Queue:
    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be > 0")
        self.a = [0] * capacity
        self.cap = capacity
        self.head = 0
        self.tail = 0
        self.size = 0

    def empty(self) -> bool:
        return self.size == 0

    def full(self) -> bool:
        return self.size == self.cap

    def push(self, x: int) -> None:
        if self.full():
            raise RuntimeError("queue full")
        self.a[self.tail] = x
        self.tail = (self.tail + 1) % self.cap
        self.size += 1

    def pop(self) -> int:
        if self.empty():
            raise RuntimeError("queue empty")
        x = self.a[self.head]
        self.head = (self.head + 1) % self.cap
        self.size -= 1
        return x

    def front(self) -> int:
        if self.empty():
            raise RuntimeError("queue empty")
        return self.a[self.head]


def main() -> None:
    q = Queue(3)
    q.push(1)
    q.push(2)
    q.push(3)
    print(q.front())
    print(q.pop())
    q.push(4)
    while not q.empty():
        print(q.pop())


if __name__ == "__main__":
    main()
