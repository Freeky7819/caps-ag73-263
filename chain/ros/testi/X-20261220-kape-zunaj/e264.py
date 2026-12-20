"""Pogoj za smer E v 264-kapi. Glej E264.md."""

from pathlib import Path
import sys
import json

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from krog264 import rob, P, R, C, profiles, check, vh, sort

E = (101, 101, 62)
B = {p for p in C if p > (102, 99, 63)}


def dovoljen(x):
    a, b, _ = sort(x)
    return b <= 41 and (a <= 42 or b <= 39)


def mreze():
    X = [p for p in profiles(101, 45) if dovoljen(p)]
    for x in X:
        for u in X:
            if u > x:
                continue
            for y in ([u, u[::-1]] if u[0] > u[1] > u[2] else [u]):
                S = [set.intersection(*(rob(x[i], y[(-i-j) % 3]) for i in R)) for j in R]
                for a in sorted(S[0]):
                    for b in sorted(S[1]):
                        if 62-a-b not in S[2]:
                            continue
                        z = (a, b, 62-a-b)
                        views = [(x, y, z)]
                        for r in R:
                            K = sorted(((x[i], y[(i+r) % 3], z[(i-r) % 3]) for i in R),
                                       key=sum, reverse=True)
                            p = tuple(map(sum, K))
                            if p in B:
                                break
                            if p == E:
                                if not all(dovoljen(q) for q in K[:2]):
                                    break
                                views.append(K)
                        else:
                            yield views


def cena(G, g):
    x, y, z = G
    a, b, c = ((q[2]-q[1]) % 3 for q in G)
    d = (-a-b-c) % 3
    I = 364*(d == 0)
    v, h = vh(x)
    w, k = vh(y)
    u, f = vh(z)
    p = sum(x[i]*y[j]*z[(-i-j) % 3] for i in R for j in R)
    row = [364*(v+w)-101*628, 364*(h+k)-202*(729-101**2),
           364*u-62*667//2, 364*f-62*(729-62**2),
           364*p-121*101*101*62, I-121]
    row.append(2-364*((max(x) >= 42)+(max(y) >= 42)))
    for t in R:
        i, j, l = (a+t*d) % 3, (b+t*d) % 3, (c+t*d) % 3
        H = 364*(x[i]+y[j])-121*202
        L = 364*z[l]-121*62
        A = 1092*(x[i]*(x[i]-1)+y[j]*(y[j]-1))//2 - 120*101*100-100*H
        F = 364*sum(y[r]*z[(-r-i) % 3]+x[r]*z[(-r-j) % 3] for r in R)-242*101*62
        row.extend([H, A, F, L])
    row.append(1092*z[c]*(z[c]-1)//2-120*62*61//2-61*row[10])
    row.append(74*(364-I)-I*(v+w)+101*142+202*(I-121))
    row.append(31*(364-I)-I*u+62*181//2+62*(I-121))
    X, Y, Z = (101-x[a]) % 3, (101-y[b]) % 3, (62-z[c]) % 3
    for i, j, l, s in FORM:
        r = (s*(i*X+j*Y+l*Z)) % 3
        t = (s*(j*X+i*Y+l*Z)) % 3
        row.append(972-364*(r+t))
    row.append(g)
    count = sum(u >= 41 for u in x+y)
    return row, count


FORM = [(0, 1, 0, 1), (0, 1, 1, 1), (0, 1, 2, 1),
        (1, 1, 0, 2), (1, 1, 1, 2), (1, 1, 2, 2)]


def variance(G):
    x, y, z = G
    g = 62*202
    for r in R:
        H = [x[i]+y[(i+r) % 3]+z[(i-r) % 3] for i in R]
        if sort(H) == E:
            g += 364*(264*z[(H.index(62)-r) % 3]-62**2)
    return g


def run():
    check(all(p in B for p in P if p[1] >= 103))
    dane = json.loads((ROOT / "rezultati/e264.json").read_text("ascii"))
    prices = []
    for z, w in enumerate(dane):
        check(len(w) == 29 and all(type(v) is int for v in w) and min(w[6:]) >= 0)
        check(z or w[5] == 0)
        prices.append([(i, v) for i, v in enumerate(w) if v])
    check(len(prices) == 2)
    totals = [[0]*4 for _ in range(2)]
    low = [None, None]
    for views in mreze():
        n = len(views)
        g = 62*202+364*sum(264*K[2][2]-62**2 for K in views[1:])
        vec, h = cena(views[0], g)
        for K in views[1:]:
            w, j = cena(K, variance(K))
            check((w[5] > 0) == (vec[5] > 0))
            vec = [u+v for u, v in zip(vec, w)]
            h += j
        check(len(vec) == 29)
        for s, pr in enumerate(prices):
            if not s and vec[5] < 0:
                continue
            gap = 10**10*(364*h-n*(11+5*s))-sum(v*vec[i] for i, v in pr)
            check(gap > 0, (s, views, gap))
            totals[s][n-1] += 1
            if low[s] is None or gap < low[s]:
                low[s] = gap
    check(totals == [[530378, 7825, 51, 0], [1574555, 7825, 51, 0]])
    for s in range(2):
        print(s, totals[s], sum(totals[s]), low[s])


if __name__ == "__main__":
    run()
