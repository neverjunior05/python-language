"""File write & read

Run:
    python c.py
"""

from __future__ import annotations

from pathlib import Path


def main() -> None:
    base = Path(__file__).resolve().parent
    p = base / "sample.txt"

    p.write_text("Line 1\nLine 2\nLine 3\n", encoding="utf-8")

    text = p.read_text(encoding="utf-8")
    print("File content:")
    print(text)


if __name__ == "__main__":
    main()
