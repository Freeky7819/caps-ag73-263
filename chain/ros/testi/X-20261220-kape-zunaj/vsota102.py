"""Od 44 izključenih mrež do neničelne vsote oddaljene 102-kape."""

import json
import sys
from itertools import product, combinations
from pathlib import Path
from math import comb
from functools import lru_cache

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from stik40 import GRIDS as FIRST
from dodatne40 import EXTRA
from stars import check
from meja import fits5

R = range(3)
P = (40, 40, 22)
FORBIDDEN = set(FIRST + EXTRA)


def moments(x, vol):
    n = sum(x)
    a, b, c = x
    l = (vol - 1) // 2
    v = a * a + b * b + c * c - a * b - b * c - a * c
    h = (3 * a - n) * (3 * b - n) * (3 * c - n)
    return l * v - n * (vol - n) // 2, l * h - n * (vol - n * n)


def start():
    prices = []
    for a in range(43):
        for b in range(min(40, a) + 1):
            c = 102 - a - b
            if c > b or (a - b) % 3 or (a, b, c) == P:
                continue
            v, h = moments((a, b, c), 729)
            prices.append(-30 * v - h + 2430 * (1 - 364 * (a >= 41)))
    print("P", len(prices), max(prices), flush=True)
    check(max(prices) < 0)


def forms(d):
    result = set()
    for diag in product(R, repeat=d):
        h = [1, 0, 0]
        for c in diag:
            h = [h[j] + 2 * h[(j - c) % 3] for j in R]
        result.add(tuple(z // 2 for z in h))
    return result


def centered(n):
    return [
        (n - b - c, b, c)
        for b in range(21)
        for c in range(21)
        if 0 <= n - b - c <= 20 and (b - c) % 3 == 0
    ]


# Štiri smeri v ravnini. Vsak par različnih koordinat določa točko.
CELLS = [(a, b, (b - a) % 3, (b + a) % 3) for a, b in product(R, repeat=2)]
LOC = {
    (i, j, h[i], h[j]): k
    for k, h in enumerate(CELLS)
    for i, j in product(range(4), repeat=2)
    if i != j
}


def lines(t, i, j):
    return [tuple(t[LOC[i, j, a, b]] for b in R) for a in R]


def raw():
    big = centered(40)
    for x, y, z in product(big, big, centered(22)):
        if all(x[i] + y[j] + z[(-i - j) % 3] <= 42 for i, j in product(R, repeat=2)):
            yield x + y + z


def prohibited(t, profiles, ids):
    for i, j in combinations(ids, 2):
        A = [a for a in R if profiles[i][a] == 40]
        B = [b for b in R if profiles[j][b] == 40]
        for a, b in product(A, B):
            h = A[1 - A.index(a)]
            k = B[1 - B.index(b)]
            x, y, z, w = [
                t[LOC[i, j, r, s]] for r, s in ((a, b), (a, k), (h, b), (h, k))
            ]
            if (x, max(y, z), min(y, z), w) in FORBIDDEN:
                return True
    return False


@lru_cache(None)
def one(x, y, z):
    W = (x, y, z)
    e = [*moments(y, 243), *moments(z, 243)]
    e.append(
        363 * sum(x[i] * y[j] * z[(-i - j) % 3] for i, j in product(R, repeat=2))
        - 120 * 40 * 40 * 22
    )
    Q = []
    obs = []
    for i, r in enumerate(W):
        n = P[i]
        g = (r[1] - r[2]) % 3
        h = r[g]
        u, v = W[i - 2], W[i - 1]
        H = 121 * h - 40 * n
        T = 363 * comb(h, 2) - 39 * comb(n, 2) - (n - 1) * H
        J = 121 * sum(u[j] * v[(-j - g) % 3] for j in R) - 40 * sum(u) * sum(v)
        obs.append(
            (H, T, (n // 2) * (81 - H) - T, J, min(sum(u), sum(v)) * (81 - H) - J)
        )
        Q.append(n - h)
    L = [obs[2][0], obs[1][0], obs[0][2], obs[0][3], obs[2][1], obs[2][2], obs[2][4]]
    for k in (2, 3, 7, 16, 25):
        r, s, u = k // 9, k // 3 % 3, k % 3
        L.append(162 - 121 * ((r * Q[0] + s * Q[1] + u * Q[2]) % 3))
    return e + L


def cert(t):
    Z = [lines(t, i, (i + 1) % 4) for i in range(4)]
    p = [list(map(sum, X)) for X in Z]
    if any((v[1] - v[2]) % 3 for v in p):
        return
    if sum(n >= 41 for u in p for n in u) > 1:
        return
    ids = [i for i in range(4) if tuple(sorted(p[i], reverse=True)) == P]
    if any(not fits5(r, "") for X in Z for r in X):
        return
    if prohibited(t, p, ids):
        return
    values = [(-v[0]) % 3 for v in p]
    s = len(ids)
    pairs = []
    for i in ids:
        x, y, z = sorted(Z[i], key=sum, reverse=True)
        pairs.extend((one(x, y, z), one(y, x, z)))
    V = list(map(sum, zip(*pairs, strict=True)))
    variance = s * 22 * 80
    for i, j in combinations(ids, 2):
        hit = t[LOC[i, j, p[i].index(22), p[j].index(22)]]
        variance += 2 * 121 * (102 * hit - 22**2)
    return (
        V[:5],
        V[5:] + [s * (1 - 121 * sum(n >= 41 for u in p for n in u)), variance],
        s,
        values.count(0),
        values.count(1),
    )


def run():
    start()
    check(len(FORBIDDEN) == 44)
    check(max(b + 2 * c for a, b, c in forms(5)) == 162)
    data = json.loads((ROOT / "rezultati" / "vsota102.json").read_text("ascii"))
    remaining = {z for z in forms(6) if z[2]}
    rows = []
    for t in raw():
        h = cert(t)
        if h:
            rows.append(h)
    check(len(rows) > 0)
    for f, w in data:
        remaining.remove(tuple(f))
        check(all(type(z) is int for z in w) and min(w[7:]) >= 0)
        a, b, c = f

        def score(row):
            e, l, s, i, j = row
            vec = e + [s * (121 * i - a), s * (121 * j - b)] + l
            return sum(x * y for x, y in zip(w, vec, strict=True))

        worst = max(map(score, rows))
        print(f, len(rows), worst, flush=True)
        check(worst < 0)
    check(not remaining)
    print("OK")


if __name__ == "__main__":
    run()
