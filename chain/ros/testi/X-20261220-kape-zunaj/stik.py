"""Preseki 42 in 41 z vsaj 16 skupnimi točkami, pri dveh 41 tudi 15."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from kriz import (
    bank41,
    faces,
    affine,
    canonical,
    row,
    sig,
    check,
    defaultdict,
    encode,
    right,
)
from orbits import deletions
from face import DELTA


def classify(bank, only15=False):
    cells = []
    index = defaultdict(list)
    families = [(41, bank)]
    if not only15:
        families.insert(0, (42, [tuple(DELTA), *deletions(3)]))
    for n, models in families:
        for X in models:
            for F in faces(X):
                for i, T in enumerate(F):
                    if len(T) != 15 if only15 else len(T) < 16:
                        continue
                    y, z = (F[j] for j in range(3) if j != i)
                    q = sig(T)
                    for k in index[q]:
                        x, b = cells[k]
                        g = next(affine(T, x), None)
                        if g is not None:
                            break
                    else:
                        x = row(T)
                        b = {41: set(), 42: set()}
                        index[q].append(len(cells))
                        cells.append((x, b))
                        g = bytes(range(81))
                    b[n].add(canonical([g[t] for t in y], [g[t] for t in z]))
    print("Celic", len(cells), flush=True)
    return cells


def axes(choices, G):
    base = []
    allpairs = set()
    for y, z in sorted(choices):
        if (y, z) in allpairs:
            continue
        base.append((y, z))
        allpairs.update(right([(y, z)], G))
    return base, sorted(allpairs)


def task(entry):
    j, (x, b) = entry
    G = list(affine(x, x))
    a, r = axes(b[42], G)
    c, s = axes(b[41], G)

    return x, a, r, c, s


def blocks(entry, kinds):
    j, pairs = entry
    x, a, r, c, s = pairs
    for kind, L, R in ((4242, a, r), (4241, a, s), (4141, c, s)):
        if not L or not R or kind not in kinds:
            continue
        suffix = "".join(encode(y) + encode(z) for y, z in R).encode("ascii")
        step = max(1, (2000000 if len(x) == 15 else 100000) // len(R))
        for lo in range(0, len(L), step):
            seq = L[lo : lo + step]
            data = f"{j} {kind} {len(seq)} {len(R)}\n" + encode(x)
            data += "".join(encode(y) + encode(z) for y, z in seq)
            yield (j, kind, lo, len(x), len(seq), len(R), data.encode("ascii"), suffix)


def solve(job):
    import subprocess

    exe, values = job
    j, kind, lo, size, l, r, p, q = values
    proc = subprocess.run([exe], input=p + q, stdout=subprocess.PIPE, check=True)
    stats = list(map(int, proc.stdout.split()))
    check(len(stats) == 9 and stats[:5] == [j, kind, l, r, l * r] and stats[8] == 0)
    check(stats[4] >= stats[5] >= stats[7] >= 0 and stats[6] >= stats[5])
    return [j, kind, lo, size, *stats[2:]]


def run():
    from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

    if len(sys.argv) not in (3, 4):
        raise SystemExit("stik.py EXE 42|41|15 [1..16]")
    exe = str(Path(sys.argv[1]).resolve(strict=True))
    mode = sys.argv[2]
    workers = int(sys.argv[3]) if len(sys.argv) == 4 else 1
    check(mode in ("41", "42", "15") and 1 <= workers <= 16)
    kinds = [4242, 4241] if mode == "42" else [4141]
    bank = bank41()
    cells = classify(bank, mode == "15")
    with ProcessPoolExecutor(workers) as pool:
        axeslist = list(pool.map(task, enumerate(cells)))
    jobs = ((exe, z) for entry in enumerate(axeslist) for z in blocks(entry, kinds))
    archive = ROOT / "rezultati" / ("stik" + mode + ".txt")
    ref = [list(map(int, t.split())) for t in archive.read_text("ascii").splitlines()]
    with ThreadPoolExecutor(workers) as pool:
        result = []
        for i, z in enumerate(pool.map(solve, jobs)):
            result.append(z)
            if i % 50 == 0:
                print("Blok", i, "od", len(ref), flush=True)
    check(sorted(result) == ref)
    for k in kinds:
        print(k, *(sum(s[j] for s in result if s[1] == k) for j in range(6, 11)))
    print("PASS")


if __name__ == "__main__":
    run()
