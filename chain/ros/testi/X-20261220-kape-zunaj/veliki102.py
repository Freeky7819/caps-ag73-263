"""Od največjega sloja 45, 44 ali 43 do protislovja pri oddaljeni 102."""

from pathlib import Path
import sys, json
from math import comb
from collections import Counter
from itertools import product

ROOT = Path(__file__).resolve().parent
sys.path[:0] = [
    str(ROOT),
    str(ROOT.parent / "X-20261219-kape-kompas" / "astra"),
    str(ROOT.parent / "X-20261219-kape-pogledi"),
]
from sam104 import verify, row, matrices, fixed, m, dot, forms, geometry, check
from views import others
from stars import V, N, P
from face import vec
from stik102 import few


def stages(t):
    a, b, c = t
    cs = [u for u in product(range(3), repeat=3) if dot(u, t) == 1]
    allowed = {
        q for q in m.profiles(102, a) if q[1] <= 41 and (q[0] < 42 or q[1] <= 40)
    }
    for X in matrices(t, allowed):
        x, y, z = X
        if max(y + z) > 16:
            continue
        if any(sum(w) >= 41 and w[0] >= 15 for W in others(X) for w in W):
            continue
        # Pri 44 ne uporabimo stare enačbe za sekante skozi izbrisano točko.
        E, L = row(t, X, cs, a != 44)
        if a == 44:
            L.extend(fixed(t, X)[-1])
        d = fixed(t, X)[0] if a != 45 else None
        yield X, E, L, d


def partition(t, M, k):
    for X, E, L, d in M:
        if k == 0 and d:
            continue
        yield X, E + ([121 * int(bool(d)) - 81] if k == 1 else []), L


def center(t, X):
    s = [(v[1] - v[2]) % 3 for v in X]
    i, j = [l for l in range(3) if t[l] % 3][:2]
    o = [0, 0, 0]
    for l in (i, j):
        o[l] = (t[l] * s[l]) % 3
    f = 3 - i - j
    o[f] = (-o[i] - o[j]) % 3
    d = (s[f] - t[f] * o[f]) % 3
    return tuple(tuple(v[k:] + v[:k]) for v, k in zip(X, o)), d


def obs(t, X, i, g):
    h = X[i][g]
    n = t[i]
    H = 121 * h - 40 * n
    r5 = 363 * comb(h, 2) - 39 * comb(n, 2) - (n - 1) * H
    j, k = (i + 1) % 3, (i + 2) % 3
    r = 121 * sum(X[j][a] * X[k][(-g - a) % 3] for a in range(3)) - 40 * t[j] * t[k]
    sp = min(X[0]) <= 9
    W = 81 * 19 * n + 36 * H - 81 * 121 * h * sp
    return [
        H,
        81 - H,
        r5,
        (5 if i == 0 else n // 2) * (81 - H) - r5,
        r,
        min(t[j], t[k]) * (81 - H) - r,
        W,
        81 * 198 - W,
    ]


def pair(t, X, i, g, s):
    a = obs(t, X, i, (g + s) % 3)
    b = obs(t, X, i, (g - s) % 3)
    v = obs(t, X, i, g)
    return [p + q for p, q in zip(a, b)] + [162 - v[0] - a[0] - b[0]]


def advanced(t, M, k):
    for X, E, L in partition(t, M, k):
        x, d = center(t, X)
        s = (43 - x[0][0]) % 3
        check(s in (0, 1))
        e = E + [121 * int(sorted(X[0]) == [7, 18, 18]) - 2]
        l = list(L)
        for r, i in product(range(3) if k else (0,), range(3)):
            u = pair(t, x, i, (r * d) % 3, s)
            if i == r == 0:
                e.extend([u[0], u[2]])
            l.extend(u)
        yield x, e, l


def mbank():
    U = [vec(i) for i in V if i < N[i]]
    vals = [[dot(vec(i), u) for u in U] for i in V]
    check(all(sum(vals[i][j] for i in P) % 3 == 0 for j in range(121)))
    bank = set()
    for B in few(2):
        X = [
            tuple(sorted(sum(int(vals[b][j] == k) for b in B) for k in range(3)))
            for j in range(121)
        ]
        check(X.count((7, 18, 18)) == 2)
        for D in vals[1:]:
            bank.add(
                tuple(sorted(Counter((z, int(v != 0)) for z, v in zip(X, D)).items()))
            )
    return sorted(bank)


def q(X):
    return sum(sum(v) - v[0] for v in X) % 3


def form(R, f):
    return [
        (x, e + [121 * int(q(x) == j) - f[j - 1] for j in (1, 2)], l) for x, e, l in R
    ]


def line(t, R, H):
    labels = dict(H)
    for x, e, l in R:
        if q(x) == 1:
            continue
        s = int(q(x) == 2)
        v = tuple(sorted(x[0])), s
        if v not in labels:
            continue
        yield x, e + [121 * int(v == k) - f for k, f in H], l + sum(
            (pair(t, x, i, 0, s) for i in range(3)), []
        )


def centered44(t, M):
    # Tri kvadratne forme glede na ista tri izhodišča.
    for X, e, l, d in M:
        if d:
            continue
        B, delta = center(t, X)
        check(delta == 0)
        q = [n - r[0] for n, r in zip(t, B)]
        yield X, e, l + [
            162 - 121 * (dot(v, q) % 3) for v in product(range(3), repeat=3) if any(v)
        ]


def run():
    data = json.loads((ROOT / "rezultati" / "veliki102.json").read_text("ascii"))
    geometry()
    B = mbank()
    check(len(B) == 13)
    total = 0

    def test(t, k, R):
        nonlocal total
        w = data.pop(str((t, k)))
        total += verify((t, k), ((E, L) for X, E, L in R), w)

    for a in range(45, 42, -1):
        for b in range(39, (102 - a + 1) // 2 - 1, -1):
            t = (a, b, 102 - a - b)
            M = list(stages(t))
            if a == 44 and b in (29, 32):
                check(max(i + 2 * j for i, j in forms(5)) == 162)
                test(t, 1, partition(t, M, 1))
                test(t, 0, centered44(t, M))
                continue
            if a != 43 or b >= 35:
                test(t, -1, partition(t, M, -1))
                continue
            for k in (0, 1):
                if b == 33 or k != int(b in (32, 30)):
                    test(t, "d" + str(k), partition(t, M, k))
                    continue
                R = list(advanced(t, M, k))
                if k:
                    test(t, "pair", R)
                    continue
                for f in sorted(forms(5)):
                    if f != (0, 81):
                        test(t, f, form(R, f))
                for j, H in enumerate(B):
                    test(t, j, line(t, R, H))
    check(not data)
    print("Preizkusov", total)
    print("Oddaljena 102 ima a<=42 ob vhodih v STO_DVE.md.")


if __name__ == "__main__":
    run()
