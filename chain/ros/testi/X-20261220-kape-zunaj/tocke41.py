"""Od štirih izjem pri (41,41,20) do protislovja s cenami na točkah."""

from pathlib import Path
import sys
import json
from collections import Counter


ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from par41 import H, verify, sorted3
from modeli import N, bank41, check
from face import dot, vec

R = range(3)
NORMALS = [x for x in range(1, 243) if x < N[x]]
DOT = [[dot(vec(u), vec(t)) for t in range(243)] for u in NORMALS]


def profile(X, d):
    k = Counter(d[t] for t in X)
    return tuple(k[j] for j in R)


def models(want):
    found = {j: [] for j in want}
    for X in bank41():
        h = Counter(sorted3(profile(X, d)) for d in DOT)
        i = H.index(h)
        if i in found:
            found[i].append(X)
    out = {}
    for i, models in found.items():
        (x,) = models
        check(all(sum(d[p] for p in x) % 3 == 0 for d in DOT))
        out[i] = x
    return out


def centered(n):
    return [
        (n - b - c, b, c)
        for b in range(n + 1)
        for c in range(n - b + 1)
        if (b - c) % 3 == 0
    ]


def grids(x, Y, Z):
    for y in Y:
        # Velikosti transverzal za vse tri premike tretje vrstice.
        top = [max(x[i] + y[(-i - g) % 3] for i in R) for g in R]
        for z in Z:
            if all(z[g] + top[g] <= 40 for g in R):
                yield y, z


def moments(z):
    a, b, c = z
    v = a * a + b * b + c * c - a * b - b * c - a * c
    h = (2 * a - b - c) * (2 * b - a - c) * (2 * c - a - b)
    return 121 * v - 20 * (243 - 20) // 2, 121 * h - 20 * (243 - 20**2)


def prove(i, j, X, rows):
    hist = Counter()
    sym = Counter()
    m = [0, 0]
    points = []
    for kind, *indices, w in rows:
        check(all(type(q) is int for q in [*indices, w]))
        if kind == "hist":
            check(tuple(indices) in H[j])
            hist[tuple(indices)] += w
        elif kind == "sym":
            u, v = tuple(indices[:3]), tuple(indices[3:])
            check(i == j and u in H[i] and v in H[j])
            sym[u, v] += w
            sym[v, u] -= w
        elif kind == "m":
            (k,) = indices
            check(k in (0, 1))
            m[k] += w
        else:
            layer, p, k = indices
            check(kind == "p" and p in range(243))
            check(
                (layer == 0 and p in X and k == 4)
                or (layer in (1, 2) and k == 0 and w >= 0)
            )
            points.append((layer, p, w))
    Y = [y for y in centered(41) if sorted3(y) in H[j]]
    Z = centered(20)
    const = sum(w * H[j][t] for t, w in hist.items())
    count = 0
    upper = 0
    for d in DOT:
        x = profile(X, d)
        U = sorted3(x)
        coeff = [[0] * 3 for _ in R]
        for layer, p, w in points:
            coeff[layer][d[p]] += w
        best = None
        for y, z in grids(x, Y, Z):
            V = sorted3(y)
            v, h = moments(z)
            s = m[0] * v + m[1] * h + 121 * hist[V] - const + sym[U, V]
            for g in R:
                pairs = sum(y[t] * z[(-g - t) % 3] for t in R)
                s += coeff[0][g] * (121 * pairs - 40 * 41 * 20)
                s += coeff[1][g] * (121 * y[g] - 40 * 41)
                s += coeff[2][g] * (121 * z[g] - 40 * 20)
            count += 1
            if best is None or s > best:
                best = s
        check(best is not None)
        upper += best
    print(i, j, count, upper, flush=True)
    check(upper < 0)
    return count


def run():
    rest = set(verify())
    data = json.loads((ROOT / "rezultati" / "tocke41.json").read_text("ascii"))
    bank = models({i for a, b, h in rest for i in (a, b)})
    total = 0
    for i, j, rows in data:
        rest.remove((min(i, j), max(i, j), 0))
        total += prove(i, j, bank[i], rows)
    check(not rest)
    print(total, "OK")


if __name__ == "__main__":
    run()
