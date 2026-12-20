"""Nezrcalna para P,Q v F3^5 do šest skupnih izbrisov."""

import sys
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "X-20261219-kape-kompas" / "astra"))
import stars
from stars import check, matrix, allchoices


def run():
    if len(sys.argv) != 3:
        raise SystemExit("izbrisa.py EXE 98|99|100")
    n = int(sys.argv[2])
    check(98 <= n <= 100)
    exe = Path(sys.argv[1]).resolve(strict=True)
    ms = [
        tuple(map(int, l.split()))
        for l in Path(stars.__file__).with_name("okviri.txt").read_text().splitlines()
    ]
    check(len(ms) == 3936)
    rows = [[n - 90, 6, len(ms)], *allchoices(), *[matrix(m) for m in ms]]
    buf = "".join(" ".join(map(str, row)) + "\n" for row in rows)
    lines = subprocess.check_output([str(exe)], input=buf.encode("ascii")).splitlines()
    a = b = 0
    for i, line in zip(range(len(ms)), lines, strict=True):
        k, r, bad, nodes = map(int, line.split())
        check(k == i and 0 <= r <= 484 and bad == 0 and nodes >= b + 484 - r)
        a += r
        b = nodes
    check(a == 22)
    print("Parov", 484 * len(ms), "zrcalnih", a, "vozlišč", b)
    print("Do šest izbrisov, meja", n - 91, "+ e za nezrcalne pare. PASS")


if __name__ == "__main__":
    run()
