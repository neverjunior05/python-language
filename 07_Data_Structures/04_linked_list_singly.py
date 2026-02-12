"""Singly Linked List

Run:
    python c.py
"""

from __future__ import annotations

class Node:
    __slots__ = ("data", "next")

    def __init__(self, data: int, next: "Node | None" = None) -> None:
        self.data = data
        self.next = next


class SinglyLinkedList:
    def __init__(self) -> None:
        self.head: Node | None = None

    def push_front(self, x: int) -> None:
        self.head = Node(x, self.head)

    def push_back(self, x: int) -> None:
        n = Node(x)
        if not self.head:
            self.head = n
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = n

    def to_list(self) -> list[int]:
        out: list[int] = []
        cur = self.head
        while cur:
            out.append(cur.data)
            cur = cur.next
        return out


def main() -> None:
    ll = SinglyLinkedList()
    ll.push_back(10)
    ll.push_back(20)
    ll.push_front(5)
    print(ll.to_list())


if __name__ == "__main__":
    main()
