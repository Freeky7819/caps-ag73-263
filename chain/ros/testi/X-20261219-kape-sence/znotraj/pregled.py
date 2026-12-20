"""Obnovi lege in preveri izpis jedra. Veliki binarni vhod je začasen."""

from pathlib import Path
from collections import Counter
import json
import sys
import subprocess
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
astra = root.parents[1] / "X-20261219-kape-kompas" / "astra"
sys.path.insert(0, str(astra))
from spomin import auto, injections, setup
from sedemnajst import classes
from stars import A, N, P
from meja import check


def expected():
    raw = [
        json.loads((astra / (name + ".json")).read_text("ascii"))
        for name in ("sedemnajst", "izbris17")
    ]
    out = []
    for a, b in zip(*raw, strict=True):
        check(a[:2] == b[:2])
        out.append((a[0], a[1], a[2], b[2]))
    check(len(out) == 143 and sum(t[1] for t in out) == 376272675)
    return out


def write(path):
    G = auto()
    X = sorted(classes())
    check([x.hex() for x in X] == [t[0] for t in expected()])
    with path.open("xb") as f:
        f.write(bytes(P))
        for x in X:
            order, tab, Y = setup(x, G)
            peak = max(Counter(A[i][N[j]] for i in x for j in x if i != j).values())
            check(len(order) < 65536 and len(Y) == 17)
            f.write(bytes(Y) + bytes([peak]) + len(order).to_bytes(2, "little"))
            for a, b in order:
                f.write(bytes([a, b]))
            if x == X[0]:
                mapping = tab
            else:
                check(tab == mapping)
        for t in mapping:
            for v in t:
                f.write((v + 1).to_bytes(2, "little"))
        for i, m in enumerate(injections(G), 1):
            check(len(m) == 81)
            f.write(m)
        check(i == 4077216)
    print("Vhod", len(X), "tipov", i, "vložitev", flush=True)


def verify(lines):
    rows = sorted(tuple(map(int, line.split())) for line in lines)
    ref = expected()
    for i, (r, (_, total, old0, old1)) in enumerate(zip(rows, ref, strict=True)):
        check(len(r) == 17 and r[0] == i and min(r) >= 0)
        check((r[1], r[3], r[8]) == (total, old0, old1))
        for k in (2, 7, 12):
            hits, old, nodes, near, opened = r[k : k + 5]
            check(old <= hits <= nodes and near <= nodes and opened == 0)
    return rows


def run():
    archive = root / "rezultati" / "pogled.txt"
    rows = verify(archive.read_text("ascii").splitlines())
    if sys.argv[1:] == ["--log-only"]:
        print("Samo kontrola arhiva brez ponovitve iskanja.")
    else:
        if len(sys.argv) not in (2, 3):
            raise SystemExit("pregled.py EXE [1..32] | --log-only")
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
