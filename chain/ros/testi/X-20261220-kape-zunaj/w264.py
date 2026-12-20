"""Izločitev prve W pri 264, glej W264.md."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from krog264 import rob, R, C, profiles, check, vh, sort

W = (102, 99, 63)
B = {p for p in C if p > W} | {(101, 101, 62)}
CENE = [
    [(0, -528378259, -11102268, -233984914, -4085995, -189894748, -2311970,
      -63163613, 27836402891, 11421297342),
     (-608834393, -511355874, -10599355, -226552973, -3924322, -202944798,
      -1972810, -62645102, 28365430630, 18018801298)],
    [(0, -284050011, -5414074, -226984354, -1734165, -173320040, -2338242,
      -53438210, 22056526665, 9951710805, 5913710498),
     (-532748787, -235709790, -4210228, -226984354, -1139868, -177582929,
      -2345300, -50920274, 14375524676, 11482060003, 8629599234)],
]


def dovoljen(x):
    a, b, _ = sort(x)
    return a <= 42 and b <= 40


def mreze():
    X = [p for p in profiles(102, 45) if dovoljen(p)]
    for x in X:
        for u in profiles(99, 45):
            for y in ([u, u[::-1]] if u[0] > u[1] > u[2] else [u]):
                S = [set.intersection(*(rob(x[i], y[(-i-j) % 3]) for i in R)) for j in R]
                for a in sorted(S[0]):
                    for b in sorted(S[1]):
                        if 63-a-b not in S[2]:
                            continue
                        z = (a, b, 63-a-b)
                        for r in R:
                            K = sorted(((x[i], y[(i+r) % 3], z[(i-r) % 3]) for i in R),
                                       key=sum, reverse=True)
                            p = tuple(map(sum, K))
                            if p in B or (p == W and not dovoljen(K[0])):
                                break
                        else:
                            yield x, y, z


def cene(x, y, z):
    d = sum(q[1]-q[2] for q in (x, y, z)) % 3
    vec = [364*(d == 0)-121]
    for q, n in zip((x, y, z), W):
        v, h = vh(q)
        vec.extend([364*v-n*(729-n)//2, 364*h-n*(729-n*n)])
    p = sum(x[i]*y[j]*z[(-i-j) % 3] for i in R for j in R)
    vec.extend([364*p-121*102*99*63, 1-364*(max(x) >= 41)])
    a, b, c = sort(y)
    if b <= 41:
        yield 0, vec+[1-364*(a >= 42)]
    if c <= 23 or (a <= 41 and b <= 37):
        yield 1, vec+[364*(c <= 23)-56, 364*max(0, 23-c)-154]


def run():
    top = [None]*4
    counts = [0]*4
    for group in CENE:
        check(group[0][0] == 0 and all(min(w[8:]) >= 0 for w in group))
    for G in mreze():
        for i, v in cene(*G):
            for s, w in enumerate(CENE[i]):
                if not s and v[0] < 0:
                    continue
                score = sum(a*b for a, b in zip(w, v, strict=True))
                check(score < 0, (i, s, G, score))
                j = 2*i+s
                counts[j] += 1
                if top[j] is None or score > top[j]:
                    top[j] = score
    for i in range(4):
        check(counts[i] > 0)
        print(i, counts[i], top[i])


if __name__ == "__main__":
    run()
