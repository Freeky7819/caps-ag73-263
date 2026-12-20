"""Dodatek k 33 mrežam iz prvega pregleda."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stik40

EXTRA = [
    (17, 16, 15, 15),
    (17, 16, 16, 15),
    (17, 17, 15, 15),
    (17, 17, 16, 13),
    (17, 17, 16, 14),
    (18, 16, 16, 14),
    (18, 17, 13, 15),
    (18, 17, 15, 14),
    (18, 18, 14, 14),
    (19, 16, 15, 14),
    (19, 17, 12, 15),
]
if __name__ == "__main__":
    stik40.GRIDS = EXTRA
    stik40.main("dodatne40")
