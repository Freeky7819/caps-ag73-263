"""Če je pri 263 prva E in sta obe 101 v vsaki E oddaljeni."""

from pathlib import Path
import sys
import json
from itertools import product

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from e264 import rob, dovoljen, sort, vh, check, R, profiles
from meja import critical

T = (101, 101, 61)
P = profiles(263, 112)
C = set(critical(263, 112, 7, P))
A = {p for p in C if p > T}
F = [p for p in sorted(C, reverse=True) if p not in A]


def mreze():
    X = [p for p in profiles(101, 45) if dovoljen(p)]
    for x in X:
        for u in X:
            if u > x:
                continue
            for y in ([u, u[::-1]] if u[0] > u[1] > u[2] else [u]):
                S = [
                    set.intersection(*(rob(x[i], y[(-i - j) % 3]) for i in R))
                    for j in R
                ]
                for a in sorted(S[0]):
                    for b in sorted(S[1]):
                        if 61 - a - b not in S[2]:
                            continue
                        z = (a, b, 61 - a - b)
                        views = [(x, y, z)]
                        hist = []
                        for r in R:
                            K = sorted(
                                ((x[i], y[(i + r) % 3], z[(i - r) % 3]) for i in R),
                                key=sum,
                                reverse=True,
                            )
                            p = tuple(map(sum, K))
                            if p in A:
                                break
                            hist.append(p)
                            if p == T:
                                if not all(dovoljen(q) for q in K[:2]):
                                    break
                                views.append(K)
                        else:
                            yield views, hist


FORM = [(i, j, k) for i, j, k in product(R, repeat=3) if i + j + k and i <= j]


def ceny(G, g):
    x, y, z = G
    a, b, c = (x[2] - x[1]) % 3, (y[2] - y[1]) % 3, (z[1] - z[2]) % 3
    d = (a + b + c) % 3
    v, h = vh(x)
    w, k = vh(y)
    u, f = vh(z)
    p = sum(x[i] * y[j] * z[(-i - j) % 3] for i in R for j in R)
    row = [
        364 * (v + w) - 101 * 628,
        364 * (h + k) - 202 * (729 - 101**2),
        364 * u - 61 * 668 // 2,
        364 * f - 61 * (729 - 61**2),
        364 * p - 121 * 101 * 101 * 61,
    ]
    row.extend(
        [
            2 - 364 * sum(n >= 42 for n in x + y),
            4 - 364 * sum(n >= 41 for n in x + y),
            364 * (d == 0) - 121,
        ]
    )
    for t in R:
        i, j, l = (a + t * d) % 3, (b + t * d) % 3, (c + t * d) % 3
        H = 364 * (x[i] + y[j]) - 121 * 202
        L = 364 * z[l] - 121 * 61
        B = (
            1092 * (x[i] * (x[i] - 1) + y[j] * (y[j] - 1)) // 2
            - 120 * 101 * 100
            - 100 * H
        )
        D = 1092 * z[l] * (z[l] - 1) // 2 - 120 * 61 * 60 // 2 - 60 * L
        J = (
            364 * sum(y[r] * z[(-r - i) % 3] + x[r] * z[(-r - j) % 3] for r in R)
            - 242 * 101 * 61
        )
        W = 364 * sum(x[r] * y[(-r - l) % 3] for r in R) - 121 * 101**2
        row.extend([H, B, J, L, D, W])
    X, Y, Z = (101 - x[a]) % 3, (101 - y[b]) % 3, (61 - z[c]) % 3
    for i, j, l in FORM:
        row.append(
            972 - 364 * ((i * X + j * Y + l * Z) % 3 + (j * X + i * Y + l * Z) % 3)
        )
    row.append(g)
    return row


def variance(G):
    x, y, z = G
    g = 61 * 202
    for r in R:
        H = [x[i] + y[(i + r) % 3] + z[(i - r) % 3] for i in R]
        if sort(H) == T:
            g += 364 * (263 * z[(H.index(61) - r) % 3] - 61**2)
    return g


def run():
    check(F == [T, (101, 100, 62), (101, 99, 63), (100, 100, 63), (100, 99, 64)])
    check(all(p in A for p in P if p[1] >= 103))
    rows = json.loads((ROOT / "rezultati/e263.json").read_text("ascii"))
    check(
        [r[:3] for r in rows]
        == [[112, 2, 86], [112, 1, 70], [102, 0, 13], [102, 2, 104], [102, 1, 95]]
    )
    for cap, mode, h, price in rows:
        check(
            all(
                type(i) == type(w) == int and 0 <= i < 44 and (i < 5 or w >= 0)
                for i, w in price
            )
        )
    totals = [[0] * 4 for _ in rows]
    low = [None] * len(rows)
    for views, hist in mreze():
        n = len(views)
        g = 61 * 202 + 364 * sum(263 * K[2][2] - 61**2 for K in views[1:])
        v = ceny(views[0], g)
        for G in views[1:]:
            w = ceny(G, variance(G))
            v = [a + b for a, b in zip(v, w, strict=True)]
        check(len(v) == 44)
        high = max(q[0] for q in hist)
        count = [n - 1, sum(p in F[:3] for p in hist), sum(p in F for p in hist)]
        for j, (cap, mode, h, price) in enumerate(rows):
            if high > cap:
                continue
            gap = 10**9 * n * (364 * count[mode] - h) - sum(a * v[i] for i, a in price)
            check(gap > 0)
            totals[j][n - 1] += 1
            if low[j] is None or gap < low[j]:
                low[j] = gap
    for i, (cap, mode, h, _) in enumerate(rows):
        check(sum(totals[i]) == (1690499 if cap == 112 else 924929))
        print(
            cap, ["E", "EFG", "EFGHI"][mode], h + 2, totals[i], sum(totals[i]), low[i]
        )


if __name__ == "__main__":
    run()
