"""Izključitev profila (41,41,20) brez prečnih slojev velikosti vsaj 41."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cena102 import ROOT, json, dot, fixed, make, m, sorted3, panel
from views import diagrams

H = panel(41, "", -1)
T = (41, 41, 20)


def matrices():
    for X, p in diagrams(T, "", set(m.profiles(102, 40))):
        E, L = make(T, "", X, p)
        d, I, _, _, U0 = fixed(T, X)
        for i, h in enumerate(I):
            r5, _, r6, m1 = U0[i * 6 : i * 6 + 4]
            L.extend([r5, r6, m1, (T[i % 3] // 2) * (81 - h) - r5, h, 81 - h])
        yield sorted3(X[0]), sorted3(X[1]), E, L, d


def section(M, I, J, mode):
    left, right = (sorted(set().union(*(H[i] for i in K))) for K in (I, J))
    for x, y, e, l, d in M:
        if x not in left or y not in right or (mode == 0 and d):
            continue
        u = e + [121 * int(bool(d)) - 81] if mode == 1 else e
        yield u, l, left.index(x), right.index(y)


def columns(K):
    return sorted(set().union(*(H[i] for i in K)))


def verify():
    data = json.loads((ROOT / "rezultati" / "par41.json").read_text("ascii"))
    M = list(matrices())
    rest = {(i, j, h) for i in range(len(H)) for j in range(len(H)) for h in (0, 1)}
    count = 0
    for I, J, mode, total, w in data:
        m.check(mode in (0, 1, 2) and all(0 <= i < len(H) for i in I + J) and I and J)
        m.check(all(type(k) is int for k in w))
        tests = 0
        for E, L, u, v in section(M, I, J, mode):
            if not tests:
                n = len(E)
                r = n + len(L)
                m.check(all(k >= 0 for k in w[n:r]))
                left, right = columns(I), columns(J)
                f = w[r : r + len(left)]
                g = w[r + len(left) :]
                for K, cols, fn in [(I, left, f), (J, right, g)]:
                    m.check(len(fn) == len(cols))
                    for i in K:
                        m.check(dot([H[i].get(c, 0) for c in cols], fn) >= 0)
            m.check(len(E) == n and len(E + L) == r)
            m.check(dot(E + L, w[:r]) + f[u] + g[v] < 0)
            tests += 1
        m.check(tests == total and (tests or not w))
        count += tests
        for i in I:
            for j in J:
                for h in (0, 1):
                    if mode in (2, h):
                        rest.discard((i, j, h))
                        rest.discard((j, i, h))
    print(len(data), "potrdil,", len(M), "mrež,", count, "preizkusov", flush=True)
    return sorted({(min(i, j), max(i, j), h) for i, j, h in rest})


if __name__ == "__main__":
    print("Ostanejo", verify())
