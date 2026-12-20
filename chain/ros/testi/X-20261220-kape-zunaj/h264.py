"""Izločitev H kot edine kritične vrste v 264-kapi."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from krog264 import rob, P, R, C, profiles, check, vh, sort

H = (100, 100, 64)
B = set(C) - {H}
CENE = [
    (-182546200, -3244955, -178830647, -3191106, -156001522, -2330826,
     -38309244, 13080984481, 13080984481),
    (-189706629, -2423096, -135141282, -2049639, -144153623, -2048422,
     -38309244, 6383095684, 472792967, 4257063272),
    (-168230982, -2292963, -168230982, -2292963, -141219203, -2039074,
     -38309244, 291831, 769349, 5115119725, 291831, 769349, 5115119725),
]


def mreze():
    X = profiles(100, 45)
    for x in X:
        for u in X:
            for y in ([u, u[::-1]] if u[0] > u[1] > u[2] else [u]):
                S = [set.intersection(*(rob(x[i], y[(-i-j) % 3]) for i in R)) for j in R]
                for a in sorted(S[0]):
                    for b in sorted(S[1]):
                        if 64-a-b not in S[2]:
                            continue
                        z = (a, b, 64-a-b)
                        for r in R:
                            p = sort(x[i]+y[(i+r) % 3]+z[(i-r) % 3] for i in R)
                            if p in B:
                                break
                        else:
                            yield x, y, z


def blizu(q):
    a, b, c = sort(q)
    return c <= 23 or (a <= 41 and b <= 37)


def opazuj(x, y, z):
    i = (x[1]-x[2]) % 3
    h = x[i]
    A = 364*h-121*100
    D = 1092*h*(h-1)//2-120*4950-99*A
    F = 364*sum(y[j]*z[(-i-j) % 3] for j in R)-121*100*64
    return [50*(243-A)-D, 64*(243-A)-F, 364*(min(x) <= 23)-56]


def cene(x, y, z):
    a, b = vh(x)
    c, d = vh(y)
    e, f = vh(z)
    p = sum(x[i]*y[j]*z[(-i-j) % 3] for i in R for j in R)
    vec = [364*a-31450, 364*b-100*(729-100**2),
           364*c-31450, 364*d-100*(729-100**2),
           364*e-21280, 364*f-64*(729-64**2), 364*p-121*100*100*64]
    if sort(y)[1] <= 41:
        my = 1-364*(max(y) >= 42)
        if sort(x)[1] <= 41:
            yield 0, vec+[1-364*(max(x) >= 42), my]
        if blizu(x):
            yield 1, vec+[364*(min(x) <= 23)-56, 364*max(0, 23-min(x))-143, my]
    if blizu(x) and blizu(y):
        yield 2, vec+opazuj(x, y, z)+opazuj(y, x, z)


def run():
    check(H in C and all(p in B for p in P if p[1] >= 103))
    for w in CENE:
        check(min(w[7:]) >= 0)
    top = [None]*3
    counts = [0]*3
    for G in mreze():
        for i, vec in cene(*G):
            score = sum(a*b for a, b in zip(CENE[i], vec, strict=True))
            check(score < 0, (i, G, score))
            counts[i] += 1
            if top[i] is None or score > top[i]:
                top[i] = score
    for i in R:
        check(counts[i] > 0)
        print(i, counts[i], top[i])


if __name__ == "__main__":
    run()
