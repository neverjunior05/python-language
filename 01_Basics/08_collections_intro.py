"""Collections intro: list/tuple/set/dict

Run:
    python c.py
"""

from __future__ import annotations

def main() -> None:
    lst = [3, 1, 2]
    tpl = (10, 20, 30)
    st = {1, 2, 2, 3}
    mp = {"a": 1, "b": 2}

    lst.append(4)
    print("list:", lst)
    print("tuple:", tpl)
    print("set:", st)
    print("dict:", mp)

    # iterate
    for k, v in mp.items():
        print(k, "->", v)


if __name__ == "__main__":
    main()
