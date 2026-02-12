"""AVL Tree (insert + inorder)

Run:
    python c.py
"""

from __future__ import annotations

class Node:
    __slots__ = ("key", "h", "l", "r")

    def __init__(self, key: int) -> None:
        self.key = key
        self.h = 1
        self.l: "Node | None" = None
        self.r: "Node | None" = None


def height(n: Node | None) -> int:
    return n.h if n else 0


def update(n: Node) -> None:
    n.h = 1 + max(height(n.l), height(n.r))


def balance(n: Node | None) -> int:
    if not n:
        return 0
    return height(n.l) - height(n.r)


def rotate_right(y: Node) -> Node:
    x = y.l
    assert x is not None
    t2 = x.r
    x.r = y
    y.l = t2
    update(y)
    update(x)
    return x


def rotate_left(x: Node) -> Node:
    y = x.r
    assert y is not None
    t2 = y.l
    y.l = x
    x.r = t2
    update(x)
    update(y)
    return y


def insert(root: Node | None, key: int) -> Node:
    if not root:
        return Node(key)

    if key < root.key:
        root.l = insert(root.l, key)
    elif key > root.key:
        root.r = insert(root.r, key)
    else:
        return root

    update(root)
    b = balance(root)

    # LL
    if b > 1 and key < (root.l.key if root.l else key):
        return rotate_right(root)
    # RR
    if b < -1 and key > (root.r.key if root.r else key):
        return rotate_left(root)
    # LR
    if b > 1 and root.l and key > root.l.key:
        root.l = rotate_left(root.l)
        return rotate_right(root)
    # RL
    if b < -1 and root.r and key < root.r.key:
        root.r = rotate_right(root.r)
        return rotate_left(root)

    return root


def inorder(root: Node | None, out: list[int]) -> None:
    if not root:
        return
    inorder(root.l, out)
    out.append(root.key)
    inorder(root.r, out)


def main() -> None:
    root: Node | None = None
    for x in [10, 20, 30, 40, 50, 25]:
        root = insert(root, x)
    out: list[int] = []
    inorder(root, out)
    print(out)


if __name__ == "__main__":
    main()
