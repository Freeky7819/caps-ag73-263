"""Pri 101 preveri vse nevzporedne sloje velikosti vsaj 42 do preseka 14."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ena42 import run

if __name__ == "__main__":
    run(wider=True)
