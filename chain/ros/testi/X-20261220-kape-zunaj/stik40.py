"""Ponovitev predpisanih mrež dveh smeri (40,40,22)."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from stik102 import affine, check
from modeli import ASTRA
from stars import A, N
from itertools import combinations
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed
from time import monotonic

GRIDS = [
    (17, 16, 16, 13),
    (17, 16, 16, 14),
    (17, 17, 15, 14),
    (17, 17, 16, 12),
    (17, 17, 17, 12),
    (17, 17, 17, 13),
    (18, 16, 10, 18),
    (18, 16, 11, 17),
    (18, 16, 16, 13),
    (18, 17, 11, 17),
    (18, 17, 11, 18),
    (18, 17, 12, 16),
    (18, 17, 13, 16),
    (18, 17, 14, 14),
    (18, 17, 14, 15),
    (18, 17, 15, 13),
    (18, 17, 16, 13),
    (18, 17, 16, 14),
    (18, 17, 17, 11),
    (18, 18, 14, 13),
    (18, 18, 15, 13),
    (18, 18, 15, 14),
    (18, 18, 17, 12),
    (19, 14, 8, 19),
    (19, 15, 9, 18),
    (19, 16, 10, 17),
    (19, 16, 16, 14),
    (19, 17, 13, 15),
    (19, 17, 14, 14),
    (19, 17, 15, 14),
    (19, 18, 13, 14),
    (19, 18, 14, 14),
    (19, 18, 16, 13),
]


def models(a):
    if a == 16:
        from stik16 import classes16

        return classes16()
    rows = json.loads(
        (ASTRA / ("sedemnajst.json" if a == 17 else "lice.json")).read_text(
            encoding="utf-8"
        )
    )
    src = [bytes.fromhex(r[0]) for r in rows]
    check(len(src) == (143 if a == 17 else 20))
    if a == 17:
        from sedemnajst import classes
    else:
        from lice18 import classes
    check(sorted(classes()) == sorted(src))
    if a < 19:
        return src
    result = []
    for x in src:
        free = set(range(81)) - set(x) - {N[A[i][j]] for i, j in combinations(x, 2)}
        for v in sorted(free):
            y = bytes(sorted((*x, v)))
            if all(next(affine(y, t), None) is None for t in result):
                result.append(y)
    check(len(result) == 1)
    return result


def run(exe, x, grids, kind="PP"):
    G = list(affine(x, x))
    check(G and all({g[t] for t in x} == set(x) for g in G))
    P = [len(x), *x, len(G)]
    for g in G:
        P.extend(g)
    P.append(len(grids))
    for g in grids:
        P.extend(g[1:])
    src = " ".join(map(str, P))
    q = subprocess.run(
        [exe, kind], input=src.encode(), stdout=subprocess.PIPE, check=True
    )
    out = [list(map(int, t.split())) for t in q.stdout.splitlines()]
    check([tuple(t[:4]) for t in out] == grids)
    check(
        all(
            len(t) == 9 + (len(x) == 16 or kind == "PPD")
            and min(t[4:]) >= 0
            and t[4] * t[5] >= t[6]
            and t[7] >= t[6]
            and (len(t) == 9 or t[8] <= t[6])
            for t in out
        )
    )
    return [[x.hex(), len(G), *t] for t in out]


def main(name="stik40", kind="PP", selected=None):
    exe = str(Path(sys.argv[1]).resolve())
    a = int(sys.argv[2])
    check(a in (16, 17, 18, 19))
    workers = int(sys.argv[3])
    grids = [g for g in GRIDS if g[0] == a]
    bank = models(a)
    if selected is not None:
        bank = [x for i, x in enumerate(bank) if selected(i)]
    check(bank and grids)
    start = monotonic()
    rows = {}
    with ThreadPoolExecutor(workers) as pool:
        jobs = {pool.submit(run, exe, x, grids, kind): i for i, x in enumerate(bank)}
        for j, f in enumerate(as_completed(jobs), 1):
            i = jobs[f]
            r = rows[i] = f.result()
            print(
                j,
                len(bank),
                i,
                sum(t[6] * t[7] for t in r),
                sum(t[-1] for t in r),
                round(monotonic() - start, 1),
                flush=True,
            )
    out = [t for i in range(len(bank)) for t in rows[i]]
    s = "".join(" ".join(map(str, t)) + "\n" for t in out)
    dest = ROOT / "rezultati" / f"{name}_{a}.txt"
    check(not any(t[-1] for t in out))
    if sys.argv[4:] == ["--zapisi"]:
        dest.write_text(s, encoding="ascii")
    else:
        check(not sys.argv[4:] and dest.read_text(encoding="ascii") == s)
    print(
        a,
        len(out),
        sum(t[6] * t[7] for t in out),
        *[sum(t[j] for t in out) for j in range(8, len(out[0]))],
    )
    print("OK")


if __name__ == "__main__":
    main()
