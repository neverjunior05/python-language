"""JSON read/write

Run:
    python c.py
"""

from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    base = Path(__file__).resolve().parent
    p = base / "data.json"

    data = {"name": "Alice", "marks": [91, 88, 95]}
    p.write_text(json.dumps(data, indent=2), encoding="utf-8")

    loaded = json.loads(p.read_text(encoding="utf-8"))
    print(loaded)
    print("avg =", sum(loaded["marks"]) / len(loaded["marks"]))


if __name__ == "__main__":
    main()
