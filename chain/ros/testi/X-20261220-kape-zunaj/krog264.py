"""Pragovi pri prvi kritični T v 264-kapi. Glej KROG264.md."""

from functools import lru_cache
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "X-20261219-kape-kompas" / "astra"))
from meja import profiles, critical, fits6, sort, vh, check

T = (102, 102, 60)
R = range(3)
P = profiles(264, 112)
C = critical(264, 112, 7, P)
B = {p for p in C if p[0] > 102}
F = [p for p in C if p not in B]


@lru_cache(None)
def rob(i, j):
    def ok(k):
        n = i + j + k
        return n <= 102 or n <= 112 and (
            fits6((i, j, k), "hill", False)
            or n == 103 and fits6((i, j, k), "one", False)
        )

    return {k for k in range(46) if ok(k)}


def mreze():
    X = [p for p in profiles(102, 42) if p[1] <= 40]
    for x in X:
        for u in X:
            if u > x:
                continue
            for y in ([u, u[::-1]] if u[0] > u[1] > u[2] else [u]):
                S = [set.intersection(*(rob(x[i], y[(-i-j) % 3]) for i in R)) for j in R]
                for a in sorted(S[0]):
                    for b in sorted(S[1]):
                        if 60-a-b not in S[2]:
                            continue
                        z = (a, b, 60-a-b)
                        views = [(x, y, z)]
                        hist = []
                        for r in R:
                            K = sorted(((x[i], y[(i+r) % 3], z[(i-r) % 3]) for i in R),
                                       key=sum, reverse=True)
                            p = tuple(map(sum, K))
                            if p in B:
                                break
                            hist.append(p)
                            if p == T:
                                if any(max(q) > 42 or sort(q)[1] > 40 for q in K[:2]):
                                    break
                                views.append(K)
                        else:
                            yield hist, views


def variance(G):
    x, y, z = G
    g = 60*204
    for r in R:
        H = [x[i]+y[(i+r) % 3]+z[(i-r) % 3] for i in R]
        if sort(H) == T:
            g += 364*(264*z[(H.index(60)-r) % 3]-60**2)
    return g


def cena(G, vsota, g, meja=37):
    x, y, z = G
    a, b, c = ((q[1]-q[2]) % 3 for q in G)
    v, h = vh(x)
    w, k = vh(y)
    u, f = vh(z)
    p = sum(x[i]*y[j]*z[(-i-j) % 3] for i in R for j in R)
    e = [364*(v+w)-102*(729-102), 364*(h+k)-204*(729-102**2),
         364*u-60*(729-60)//2, 364*f-60*(729-60**2),
         364*p-121*102*102*60, vsota-121]
    l = [2-364*((max(x) >= 41)+(max(y) >= 41))]

    def form(q, d):
        I = 364*(d == 0)
        A = I*(q[0] % 3 == 1)
        B = I*(q[0] % 3 == 2)
        return I-121, 2*I+1-3*A, 4*I+2-6*A-3*B, 4*I+2-6*B-3*A

    l.extend(i+j for i, j in zip(form(x, a), form(y, b)))
    l.extend(form(z, c))

    def pair(v, n, d):
        I = 364*(d % 3 == 0)
        value = I*v-n*(243-n)//2-n*(I-121)
        return value, (364-I)*min(meja, n//2)-value

    def add(v, w, n, d, g):
        l.extend(i+j for i, j in zip(pair(v, n, d), pair(w, n, g)))

    add(v, w, 102, a, b)
    add(w, v, 102, a, b)
    add(u, u, 60, a, b)
    for d in (c, a+b+c, a+b, a-b):
        add(v, w, 102, d, d)
        add(u, u, 60, d, d)
    return e+l+[g]


def run():
    check(F == [T, (102, 101, 61), (102, 100, 62), (102, 99, 63),
                (101, 101, 62), (101, 100, 63), (101, 99, 64), (100, 100, 64)])
    check(all(p in B for p in P if p[1] >= 103))
    dane = json.loads((ROOT / "rezultati/krog264.json").read_text("ascii"))
    check([(s, ids, h) for s, ids, h, w in dane] == [
        (0, [0], 12), (0, [0, 4], 45), (0, list(range(8)), 67),
        (1, [0, 1], 13), (1, [0, 1, 2], 33),
        (1, [0, 1, 2, 4], 40), (1, list(range(8)), 63)])
    prices = []
    for s, ids, h, w in dane:
        check(len(w) == 37+s and all(type(v) is int for v in w) and min(w[5+s:]) >= 0)
        if not s:
            w.insert(5, 0)
        prices.append((s, {F[j] for j in ids}, h, [(i, v) for i, v in enumerate(w) if v]))
    totals = [0]*len(dane)
    low = [None]*len(dane)
    multiplicities = [0]*4
    for hist, views in mreze():
        n = len(views)
        multiplicities[n-1] += 1
        vsota = 364*(sum(r[1]-r[2] for r in views[0]) % 3 == 0)
        g = 60*204+364*sum(264*K[2][2]-60**2 for K in views[1:])
        vec = cena(views[0], vsota, g)
        for K in views[1:]:
            check((sum(r[1]-r[2] for r in K) % 3 == 0) == bool(vsota))
            vec = [i+j for i, j in zip(vec, cena(K, vsota, variance(K)))]
        check(len(vec) == 38)
        for i, (s, group, h, weights) in enumerate(prices):
            if not s and not vsota:
                continue
            count = sum(p in group for p in hist)
            gap = n*10**10*(364*count-h)-sum(w*vec[j] for j, w in weights)
            check(gap > 0, (i, views, gap))
            totals[i] += 1
            if low[i] is None or gap < low[i]:
                low[i] = gap
    print(multiplicities)
    check(multiplicities == [1056774, 2932, 7, 0])
    for (s, ids, h, _), n, g in zip(dane, totals, low):
        check(n > 0)
        print(s, ids, n, g, h+2)


if __name__ == "__main__":
    run()
