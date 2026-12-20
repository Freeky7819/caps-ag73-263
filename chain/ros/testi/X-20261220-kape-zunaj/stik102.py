"""Prečne 42+ in 41+ s skupno celico 15 ali več pri 102."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from stik import (
    axes,
    bank41,
    faces,
    affine,
    canonical,
    row,
    sig,
    check,
    defaultdict,
    encode,
    DELTA,
    deletions,
)
from orbits import GENERATORS
from stars import A, P, matrix
from itertools import combinations
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import subprocess


def few(size):
    maps = []
    for a, *basis in GENERATORS:
        g = [A[a][j] for j in matrix(basis)]
        check(len(set(g)) == 243 and {g[x] for x in P} == set(P))
        maps.append(g)
    left = set(combinations(sorted(P), size))
    while left:
        p = min(left)
        left.remove(p)
        stack = [p]
        for J in stack:
            for g in maps:
                z = tuple(sorted(g[x] for x in J))
                if z in left:
                    left.remove(z)
                    stack.append(z)
        yield tuple(sorted(set(P) - set(p)))


def cells102(bank, threshold):
    cells = []
    index = defaultdict(list)
    families = [(45 - d, list(few(d))) for d in (0, 1, 2)] + [
        (42, [tuple(DELTA), *deletions(3)]),
        (41, bank),
    ]
    for n, models in families:
        print(n, len(models), flush=True)
        for X in models:
            for F in faces(X):
                for i, T in enumerate(F):
                    if len(T) < threshold:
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
                        b = defaultdict(set)
                        index[q].append(len(cells))
                        cells.append((x, b))
                        g = bytes(range(81))
                    b[n].add(canonical([g[t] for t in y], [g[t] for t in z]))
    return cells


def parallel_axes(entry):
    j, (x, b) = entry
    G = list(affine(x, x))
    return x, {n: axes(choices, G) for n, choices in b.items()}


def jobs(rec):
    for i, (x, b) in enumerate(rec):
        for a in sorted(b, reverse=True):
            for j in sorted(b, reverse=True):
                if j > a or a < 42:
                    continue
                if a > 42 and len(b[j][0]) * len(b[a][1]) < len(b[a][0]) * len(b[j][1]):
                    k, L, R = 100 * j + a, b[j][0], b[a][1]
                else:
                    k, L, R = 100 * a + j, b[a][0], b[j][1]
                step = max(
                    1, (180000 if a >= 43 and len(x) >= 16 else 900000) // len(R)
                )
                tail = "".join(encode(y) + encode(z) for y, z in R).encode("ascii")
                for lo in range(0, len(L), step):
                    block = L[lo : lo + step]
                    head = f"{i} {k} {len(block)} {len(R)}\n" + encode(x)
                    head += "".join(encode(y) + encode(z) for y, z in block)
                    yield (
                        i,
                        k,
                        len(x),
                        lo,
                        len(block),
                        len(R),
                        head.encode("ascii"),
                        tail,
                    )


def solve(job, target="102"):
    exe, (j, k, size, lo, l, r, p, q) = job
    proc = subprocess.run(
        [exe, target], input=p + q, stdout=subprocess.PIPE, check=True
    )
    stats = list(map(int, proc.stdout.split()))
    check(len(stats) == 9 and stats[:5] == [j, k, l, r, l * r] and stats[8] == 0)
    check(stats[4] >= stats[5] >= stats[7] >= 0 and stats[6] >= stats[5])
    return [j, k, size, lo, *stats[2:]]


def run(target="102"):
    from functools import partial

    check(target in ("102", "101"))
    if len(sys.argv) not in (2, 3):
        raise SystemExit(f"stik{target}.py EXE [1..16]")
    exe = str(Path(sys.argv[1]).resolve(strict=True))
    workers = int(sys.argv[2]) if len(sys.argv) == 3 else 1
    check(1 <= workers <= 16)
    cells = cells102(bank41(), 15)
    with ProcessPoolExecutor(workers) as pool:
        rec = list(pool.map(parallel_axes, enumerate(cells)))
    ref = [
        list(map(int, t.split()))
        for t in (ROOT / "rezultati" / f"stik{target}.txt")
        .read_text("ascii")
        .splitlines()
    ]
    with ThreadPoolExecutor(workers) as pool:
        result = []
        for i, z in enumerate(
            pool.map(partial(solve, target=target), ((exe, q) for q in jobs(rec)))
        ):
            result.append(z)
            if i % 20 == 0:
                print("Blok", i, "od", len(ref), flush=True)
    check(sorted(result) == ref)
    for a in range(42, 46):
        print(
            a,
            *(
                sum(s[j] for s in result if max(s[1] // 100, s[1] % 100) == a)
                for j in range(6, 11)
            ),
        )
    print("PASS")


if __name__ == "__main__":
    run()
