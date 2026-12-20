"""Pokritje vseh 41-kap z modeli do afine ekvivalence."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
ASTRA = ROOT.parent / "X-20261219-kape-kompas" / "astra"
POGLEDI = ROOT.parent / "X-20261219-kape-pogledi"
sys.path[:0] = [str(ROOT), str(ASTRA), str(POGLEDI)]
from collections import Counter, defaultdict
from itertools import combinations
from stars import A, N, V, P, check, matrix
from face import orbit
from tagged import models


def all41():
    yield from models()
    shapes = orbit()
    X = shapes[0]
    n = 0
    for Y in shapes:
        remaining = set(range(81)) - {N[A[x][y]] for x in X for y in Y}
        for z in sorted(remaining):
            n += 1
            yield tuple(X) + tuple(81 + y for y in Y) + (162 + z,)
    check(n == 198)


def centered(X):
    o = 0
    for x in X:
        o = A[o][x]
    return bytes(sorted(A[o][x] for x in X))


def labels(X):
    sec = [0] * 243
    for i, x in enumerate(X):
        for y in X[:i]:
            sec[N[A[x][y]]] += 1
    check(not any(sec[x] for x in X))
    return {
        x: (sec[0], sec[N[x]], bytes(sorted(sec[N[A[x][y]]] for y in X))) for x in X
    }


def basis(X, col):
    counts = Counter(col.values())
    span = [0]
    frame = []
    for x in sorted(X, key=lambda x: (counts[col[x]], col[x], x)):
        if x not in span:
            frame.append(x)
            span += [A[x][k] for k in span] + [A[N[x]][k] for k in span]
            if len(span) == 243:
                break
    check(len(span) == 243)
    return frame, bytes(span.index(i) for i in V)


def matching(X, col, Y, lab):
    # Prekinitev dela iskanja obdrži dodatnega predstavnika.
    fr, back = basis(X, col)
    probes = [[z for z in X if back[z] < 3**i] for i in range(1, 6)]
    options = [[y for y in Y if lab[y] == col[x]] for x in fr]
    budget = 200

    def visit(span, idx):
        nonlocal budget
        for y in options[idx]:
            if y in span:
                continue
            if budget <= 0:
                return None
            budget -= 1
            L = span + [A[y][k] for k in span] + [A[N[y]][k] for k in span]
            if any(lab.get(L[back[z]]) != col[z] for z in probes[idx]):
                continue
            if idx == 4:
                g = bytes(L[k] for k in back)
                check(
                    len(set(g)) == 243
                    and matrix([g[3**i] for i in range(5)]) == list(g)
                )
                check(bytes(sorted(g[x] for x in X)) == Y)
                return g
            g = visit(L, idx + 1)
            if g is not None:
                return g

    return visit([0], 0)


def bank41():
    raw = {centered(X) for X in all41()}
    bins = defaultdict(list)
    for X in sorted(raw):
        check(len(set(X)) == len(X) == 41)
        col = labels(X)
        pool = bins[tuple(sorted(col.values()))]
        for Y, lab in pool:
            if matching(X, col, Y, lab) is not None:
                break
        else:
            pool.append((X, col))
    out = sorted(x for pool in bins.values() for x, _ in pool)
    print(
        "41 modelov pred in po preverjenih preslikavah", len(raw), len(out), flush=True
    )
    return out


if __name__ == "__main__":
    print("Preverba pokritja", len(bank41()))
