"""Stik 16 dveh smeri (40,40,22)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stik40
from itertools import combinations
from lice18 import orbits, norm, check, sig, transforms, A, N, profiles
from meja import vh
from time import monotonic


def classes16():
    def extend(X, avail):
        if len(X) >= 6:
            check(len(X) <= 9)
            F[len(X)].add(norm(X))
        while len(avail) >= max(1, 6 - len(X)):
            x = min(avail)
            avail.remove(x)
            extend(X + (x,), avail - {N[A[x][y]] for y in X})

    F = {6: set(), 7: set(), 8: set(), 9: set()}
    extend((0,), set(range(1, 27)))
    U = {j: list(orbits(F[j])) for j in (7, 8, 9)}
    T = {}
    raw = 0
    start = monotonic()
    for s, t, r in profiles(16, 9):
        v, h = vh((s, t, r))
        # Povprečje h - 4v je -122. Prag -58 izbere istih sedem profilov.
        if h > 4 * v - 58:
            continue
        check(s in U and t in F and 0 <= r <= 3)
        for x in U[s]:
            for y in sorted(F[t]):
                u = set(range(27)) - {N[A[a][b]] for a in x for b in y}
                for z in combinations(sorted(u), r):
                    if r == 3 and N[A[z[0]][z[1]]] == z[2]:
                        continue
                    Z = bytes(x) + bytes(27 + a for a in y) + bytes(54 + a for a in z)
                    raw += 1
                    opts = T.setdefault(sig(Z), [])
                    if not any(next(transforms(Z, w), None) for w in opts):
                        opts.append(Z)
        print(
            (s, t, r),
            raw,
            sum(map(len, T.values())),
            round(monotonic() - start, 1),
            flush=True,
        )
    return sum(T.values(), [])


GRIDS = [
    (16, 15, 15, 15),
    (16, 15, 15, 16),
    (16, 16, 15, 15),
    (16, 16, 16, 14),
    (16, 16, 16, 15),
]
if __name__ == "__main__":
    stik40.GRIDS = GRIDS
    stik40.main("stik16")
