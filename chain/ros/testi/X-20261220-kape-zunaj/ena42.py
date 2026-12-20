"""Dve nevzporedni 42-kapi s presekom pod 15 pri 102."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from stik102 import *
from collections import Counter


def full(T):
    from stici42 import A, N

    S = set(T)
    while True:
        Z = {N[A[i][j]] for i in S for j in S}
        if Z == S:
            return len(S) == 81
        S = Z


def build(wider=False):
    cells = []
    idx = defaultdict(list)
    missing = Counter()
    extra = [*few(0), *few(1), *few(2)] if wider else []
    for X in [tuple(DELTA), *deletions(3), *extra]:
        for F in faces(X):
            for i, T in enumerate(F):
                if len(T) > 14:
                    continue
                y, z = (F[j] for j in range(3) if j != i)
                if len(T) < 10 and not full(T):
                    missing[(len(T), len(y), len(z))] += 1
                    continue
                q = sig(T)
                for k in idx[q]:
                    x, b = cells[k]
                    g = next(affine(T, x), None)
                    if g is not None:
                        break
                else:
                    x = row(T)
                    b = defaultdict(set)
                    idx[q].append(len(cells))
                    cells.append((x, b))
                    g = bytes(range(81))
                b[len(X)].add(canonical([g[t] for t in y], [g[t] for t in z]))
    check(missing == Counter({(6, 18, 18): 4, (6, 20, 16): 3}))
    return cells


from stici42 import A, N
from itertools import permutations


def extend(S, v):
    return S + [A[v][q] for q in S] + [A[N[v]][q] for q in S]


def flat_affine(X, Y):
    x = X[0]
    S = [0]
    for p in X:
        v = A[p][N[x]]
        if v not in S:
            S = extend(S, v)
    check(len(S) == 27)
    S = extend(S, next(i for i in range(81) if i not in S))
    back = [S.index(A[i][N[x]]) for i in range(81)]
    for y, a, b, c in permutations(Y, 4):
        T = [0]
        for p in (a, b, c):
            v = A[p][N[y]]
            if v in T:
                break
            T = extend(T, v)
        else:
            if not all(A[y][T[back[i]]] in Y for i in X):
                continue
            for v in range(81):
                if v not in T:
                    L = extend(T, v)
                    yield bytes(A[y][L[j]] for j in back)


def flat():
    for F in faces(tuple(DELTA)):
        for i, T in enumerate(F):
            if len(T) != 6 or full(T):
                continue
            y, z = (F[j] for j in range(3) if j != i)
            yield row(T), canonical(y, z)


def flatentries():
    X = list(flat())
    check(len(X) == 7)
    for x, l in X:
        right = set()
        for t, (y, z) in X:
            for g in flat_affine(t, x):
                right.add(canonical([g[i] for i in y], [g[i] for i in z]))
        check(l in right)
        yield x, {42: ([l], sorted(right))}


def run(wider=False):
    from functools import partial

    target = "101" if wider else "102"
    if len(sys.argv) not in (2, 3):
        raise SystemExit("ena42.py EXE [1..16]")
    exe = str(Path(sys.argv[1]).resolve(strict=True))
    workers = int(sys.argv[2]) if len(sys.argv) == 3 else 1
    check(1 <= workers <= 16)
    C = build(wider)
    with ProcessPoolExecutor(workers) as pool:
        out = list(pool.map(parallel_axes, enumerate(C)))
    check(len(out) == 203)
    out += list(flatentries())
    with ThreadPoolExecutor(workers) as pool:
        result = list(
            pool.map(partial(solve, target=target), ((exe, q) for q in jobs(out)))
        )
    ref = [
        list(map(int, t.split()))
        for t in (ROOT / "rezultati" / ("ena101.txt" if wider else "ena42.txt"))
        .read_text("ascii")
        .splitlines()
    ]
    check(sorted(result) == ref)
    for part in (result, [r for r in result if r[0] >= 203]):
        print(len(part), *(sum(s[j] for s in part) for j in range(6, 11)))
    print("PASS")


if __name__ == "__main__":
    run()
