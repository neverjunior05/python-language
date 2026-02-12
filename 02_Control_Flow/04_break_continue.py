"""break / continue

Run:
    python c.py
"""

from __future__ import annotations

def main() -> None:
    out = []
    for i in range(1, 21):
        if i % 3 == 0:
            continue
        if i == 17:
            break
        out.append(i)

    print(out)


if __name__ == "__main__":
    main()
