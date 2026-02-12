"""Default args, *args, **kwargs

Run:
    python c.py
"""

from __future__ import annotations

def power(base: int, exp: int = 2) -> int:
    return base ** exp


def total(*nums: int) -> int:
    return sum(nums)


def describe(**info: str) -> None:
    for k, v in info.items():
        print(f"{k}={v}")


def main() -> None:
    print("power(5) =", power(5))
    print("power(2, 10) =", power(2, 10))
    print("total(1,2,3,4) =", total(1, 2, 3, 4))
    describe(name="alice", city="pune")


if __name__ == "__main__":
    main()
