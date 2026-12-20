"""Preseki 40/40 v dveh smereh Q=(40,39,23)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stik40

GRIDS = [
    (17, 17, 17, 11),
    (18, 17, 16, 12),
    (18, 17, 17, 10),
    (18, 18, 15, 12),
    (19, 18, 13, 13),
    (19, 18, 14, 13),
]
if __name__ == "__main__":
    stik40.GRIDS = GRIDS
    stik40.main("qq40", "QQ")
