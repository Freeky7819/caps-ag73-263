"""Preveri vseh 143 tipov pri 101. Isti generator kot pri 103."""

from pathlib import Path
import sys
import subprocess
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent / "X-20261219-kape-sence" / "znotraj"))
from pregled import verify, write, check


def run():
    archive = root / "rezultati" / "rez17_101.txt"
    rows = verify(archive.read_text("ascii").splitlines())
    if sys.argv[1:] == ["--log-only"]:
        print("Samo kontrola arhiva brez ponovitve iskanja.")
    else:
        if len(sys.argv) not in (2, 3):
            raise SystemExit("pregled101.py EXE [1..32] | --log-only")
        exe = Path(sys.argv[1]).resolve(strict=True)
        jobs = int(sys.argv[2]) if len(sys.argv) == 3 else 1
        check(1 <= jobs <= 32)
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "in.bin"
            write(path)
            out = subprocess.run(
                [str(exe), str(path), str(jobs)], stdout=subprocess.PIPE, check=True
            )
            check(verify(out.stdout.splitlines()) == rows)
        print("Celoten ponovljeni pregled se ujema z arhivom. PASS")
    print(len(rows), "tipov,", sum(r[1] for r in rows), "leg")
    print("d prag prejsnji vozlisca blizu odprto")
    for d, k in enumerate((2, 7, 12)):
        print(d, *(sum(r[j] for r in rows) for j in range(k, k + 5)))


if __name__ == "__main__":
    run()
