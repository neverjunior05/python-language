"""Stack (LIFO)

Run:
    python c.py
"""

from __future__ import annotations

class Stack:
    def __init__(self) -> None:
        self._a: list[int] = []

    def push(self, x: int) -> None:
        self._a.append(x)

    def pop(self) -> int:
        return self._a.pop()

    def top(self) -> int:
        return self._a[-1]

    def empty(self) -> bool:
        return not self._a

    def __len__(self) -> int:
        return len(self._a)


def main() -> None:
    st = Stack()
    st.push(10)
    st.push(20)
    st.push(30)
    print("top:", st.top(), "len:", len(st))
    print("pop:", st.pop())
    print("top:", st.top(), "len:", len(st))


if __name__ == "__main__":
    main()
