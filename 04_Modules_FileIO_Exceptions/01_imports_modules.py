"""Imports & standard modules

Run:
    python c.py
"""

from __future__ import annotations

import math
import random


def main() -> None:
    print("sqrt(81) =", math.sqrt(81))
    print("pi =", math.pi)
    random.seed(0)
    print("random sample:", [random.randint(1, 10) for _ in range(5)])


if __name__ == "__main__":
    main()
