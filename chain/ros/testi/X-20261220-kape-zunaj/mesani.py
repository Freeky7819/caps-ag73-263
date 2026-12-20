"""Oddaljena 101, presek 41 z vsaj 42 v 10 do 14 točkah."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from oba41 import middle, full, encode
from stik102 import (
    bank41,
    defaultdict,
    sig,
    DELTA,
    deletions,
    few,
    faces,
    affine,
    canonical,
    parallel_axes,
    jobs,
    solve,
    ROOT,
    check,
    ThreadPoolExecutor,
)
from functools import partial


def join(C, tiny=False):
    idx = defaultdict(list)
    for j, (x, b) in enumerate(C):
        idx[sig(x)].append(j)
    for X in [tuple(DELTA), *deletions(3), *few(0), *few(1), *few(2)]:
        for F in faces(X):
            for i, T in enumerate(F):
                if tiny:
                    if not (5 <= len(T) <= 9 and full(T)):
                        continue
                elif not (10 <= len(T) <= 14):
                    continue
                y, z = (F[k] for k in range(3) if k != i)
                for k in idx[sig(T)]:
                    x, b = C[k]
                    g = next(affine(T, x), None)
                    if g is not None:
                        b[len(X)].add(canonical([g[t] for t in y], [g[t] for t in z]))
                        break
    return C


def run():
    if len(sys.argv) not in (2, 3):
        raise SystemExit("mesani.py EXE [1..16]")
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    check(1 <= n <= 16)
    exe = str(Path(sys.argv[1]).resolve(strict=True))
    C = join(middle(bank41()))
    C = [(x, b) for x, b in C if len(b) > 1]
    rec = list(map(parallel_axes, enumerate(C)))
    J = (q for q in jobs(rec) if min(q[1] // 100, q[1] % 100) == 41)
    ref = [
        list(map(int, t.split()))
        for t in (ROOT / "rezultati" / "mesani.txt").read_text("ascii").splitlines()
    ]
    with ThreadPoolExecutor(n) as pool:
        result = list(pool.map(partial(solve, target="101"), ((exe, q) for q in J)))
    check(sorted(result) == ref)
    print(len(result), *(sum(q[i] for q in result) for i in range(6, 11)))
    print("PASS")


if __name__ == "__main__":
    run()
