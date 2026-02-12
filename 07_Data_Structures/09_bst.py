"""Binary Search Tree (BST)

Run:
    python c.py
"""

from __future__ import annotations

class Node:
    __slots__ = ("key", "l", "r")

    def __init__(self, key: int) -> None:
        self.key = key
        self.l: "Node | None" = None
        self.r: "Node | None" = None


def insert(root: Node | None, key: int) -> Node:
    if not root:
        return Node(key)
    if key < root.key:
        root.l = insert(root.l, key)
    elif key > root.key:
        root.r = insert(root.r, key)
    return root


def search(root: Node | None, key: int) -> bool:
    if not root:
        return False
    if root.key == key:
        return True
    return search(root.l, key) if key < root.key else search(root.r, key)


def inorder(root: Node | None, out: list[int]) -> None:
    if not root:
        return
    inorder(root.l, out)
    out.append(root.key)
    inorder(root.r, out)


def main() -> None:
    root: Node | None = None
    for x in [50, 30, 70, 20, 40, 60, 80]:
        root = insert(root, x)

    out: list[int] = []
    inorder(root, out)
    print("inorder:", out)
    print("search 60:", search(root, 60))
    print("search 99:", search(root, 99))


if __name__ == "__main__":
    main()
