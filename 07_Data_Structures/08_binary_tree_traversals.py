"""Binary Tree Traversals

Run:
    python c.py
"""

from __future__ import annotations

class Node:
    __slots__ = ("val", "l", "r")

    def __init__(self, val: int) -> None:
        self.val = val
        self.l: "Node | None" = None
        self.r: "Node | None" = None


def preorder(root: Node | None, out: list[int]) -> None:
    if not root:
        return
    out.append(root.val)
    preorder(root.l, out)
    preorder(root.r, out)


def inorder(root: Node | None, out: list[int]) -> None:
    if not root:
        return
    inorder(root.l, out)
    out.append(root.val)
    inorder(root.r, out)


def postorder(root: Node | None, out: list[int]) -> None:
    if not root:
        return
    postorder(root.l, out)
    postorder(root.r, out)
    out.append(root.val)


def main() -> None:
    root = Node(1)
    root.l = Node(2)
    root.r = Node(3)
    root.l.l = Node(4)
    root.l.r = Node(5)

    a: list[int] = []
    preorder(root, a)
    print("pre:", a)

    a = []
    inorder(root, a)
    print("in:", a)

    a = []
    postorder(root, a)
    print("post:", a)


if __name__ == "__main__":
    main()
