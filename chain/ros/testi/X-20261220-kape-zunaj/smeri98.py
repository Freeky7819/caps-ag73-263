"""Nevzporedni 42+ pri 98."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from smeri100 import run

if __name__ == "__main__":
    run("98")
