"""Doubly Linked List

Run:
    python c.py
"""

from __future__ import annotations

class Node:
    __slots__ = ("data", "prev", "next")

    def __init__(self, data: int) -> None:
        self.data = data
        self.prev: "Node | None" = None
        self.next: "Node | None" = None


class DoublyLinkedList:
    def __init__(self) -> None:
        self.head: Node | None = None
        self.tail: Node | None = None

    def push_back(self, x: int) -> None:
        n = Node(x)
        if not self.head:
            self.head = self.tail = n
            return
        assert self.tail is not None
        self.tail.next = n
        n.prev = self.tail
        self.tail = n

    def forward(self) -> list[int]:
        out: list[int] = []
        cur = self.head
        while cur:
            out.append(cur.data)
            cur = cur.next
        return out

    def backward(self) -> list[int]:
        out: list[int] = []
        cur = self.tail
        while cur:
            out.append(cur.data)
            cur = cur.prev
        return out


def main() -> None:
    dl = DoublyLinkedList()
    for x in [10, 20, 30, 40]:
        dl.push_back(x)
    print("forward:", dl.forward())
    print("backward:", dl.backward())


if __name__ == "__main__":
    main()
