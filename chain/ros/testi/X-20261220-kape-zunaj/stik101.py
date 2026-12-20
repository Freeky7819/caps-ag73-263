"""Pri 101 ponovi iste bloke kot pri 102 z eno točko manj."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stik102 import run

if __name__ == "__main__":
    run("101")
