"""Hitra kontrola vhodov v SESTAVA.md. Brez uvoza dokaznih programov."""

from collections import Counter
from itertools import combinations, product
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
ASTRA = ROOT.parent / "X-20261219-kape-kompas" / "astra"


def check(ok, where):
    if not ok:
        raise ValueError(where)


def cap(points, d, n):
    S = set(points)
    check(len(S) == len(points) == n, (d, n))
    for x in S:
        check(len(x) == d and set(x) <= {0, 1, 2}, x)
    for x, y in combinations(S, 2):
        check(tuple((-a - b) % 3 for a, b in zip(x, y)) not in S, (x, y))


def vh(p):
    a, b, c = p
    n = sum(p)
    return (
        a * a + b * b + c * c - a * b - b * c - c * a,
        (3 * a - n) * (3 * b - n) * (3 * c - n),
    )


def profiles(n, bound):
    return [
        (a, b, n - a - b)
        for a in range(bound + 1)
        for b in range(a + 1)
        if 0 <= n - a - b <= b
    ]


def moments16():
    q, n, L = 81, 16, 40
    V = n * (q - n) // 2
    H = n * (q - n * n)
    check((V, H, H - 4 * V) == (13 * L, -70 * L, -122 * L), (V, H))
    P = profiles(n, 9)
    many = {p for p in P if vh(p)[1] - 4 * vh(p)[0] <= -58}
    few = {p for p in P if L * (vh(p)[1] - 4 * vh(p)[0]) <= H - 4 * V}
    check(many == few and len(few) == 7, (few, many))
    print("16, povprečji 13 in -70, oba praga", sorted(few, reverse=True))
    return few


def models():
    selected = moments16()
    normals = [
        v for v in product(range(3), repeat=4) if next((x for x in v if x), 0) == 1
    ]
    check(len(normals) == 40, "normale")
    for n, count in [(16, 748), (17, 143), (18, 20), (19, 1)]:
        name = "stik16" if n == 16 else "stik40"
        path = ROOT / "rezultati" / f"{name}_{n}.txt"
        ids = {line.split()[0] for line in path.read_text("ascii").splitlines()}
        check(len(ids) == count, n)
        for rep in sorted(ids):
            raw = bytes.fromhex(rep)
            check(max(raw) < 81, rep)
            X = [tuple(t // 3**i % 3 for i in range(4)) for t in raw]
            cap(X, 4, n)
            directions = []
            for u in normals:
                levels = [0, 0, 0]
                for x in X:
                    levels[sum(a * b for a, b in zip(x, u)) % 3] += 1
                directions.append(tuple(sorted(levels, reverse=True)))
            V, H = map(sum, zip(*map(vh, directions)))
            check((2 * V, H) == (n * (81 - n), n * (81 - n * n)), rep)
            if n == 16:
                check(selected.intersection(directions), rep)
        print("Preverjeni modeli in oba momenta", n, count)


def grids(name, expected):
    rows, _ = json.loads((ASTRA / name).read_text("ascii"))
    check(len(rows) == len(set(map(tuple, rows))) == expected, name)
    types = Counter()
    for t in rows:
        k, a, b, c, d = t
        check(k in (0, 1, 2) and a in (16, 17, 18, 19), t)
        types[k] += 1
        u, v = (39 if k == 2 else 40), (39 if k else 40)
        M = (
            (a, b, 40 - a - b),
            (c, d, u - c - d),
            (40 - a - c, v - b - d, 22 - u - v + a + b + c + d),
        )
        check(sum(map(sum, M)) == 102 and all(0 <= z <= 20 for r in M for z in r), t)
        sizes = [40, u, 62 - u, 40, v, 62 - v]
        for j in (-1, 1):
            for i in range(3):
                sizes.append(sum(M[r][(i + j * r) % 3] for r in range(3)))
        check(max(sizes) <= 42 and sum(z >= 41 for z in sizes) <= 1, t)
        options = []
        for i, j in product(range(2 if k < 2 else 1), range(2 if k == 0 else 1)):
            x, y, z, w = M[i][j], M[i][1 - j], M[1 - i][j], M[1 - i][1 - j]
            options.append([x, y, z, w])
            if k != 1:
                options.append([x, z, y, w])
        check(max(options) == t[1:], t)
    print(name, "PP, PQ, QQ", [types[i] for i in range(3)])


def critical(n, expected):
    P = profiles(n, 112)
    q = 3**7
    v, h = vh(P[0])
    V = n * (q - n) // 2 - (q - 1) // 2 * v
    H = n * (q - n * n) - (q - 1) // 2 * h
    check(V > 0, n)
    C = [p for p in P if vh(p)[0] > v and (vh(p)[1] - h) * V <= (vh(p)[0] - v) * H]
    check((len(P), len(C)) == expected, n)
    print(
        "Točk, profilov, kritičnih",
        n,
        *expected,
        "do 102",
        [p for p in C if p[0] <= 102],
    )


if __name__ == "__main__":
    pts = (ASTRA / "kapa236.txt").read_text("ascii").splitlines()
    cap([tuple(map(int, x)) for x in pts], 7, 236)
    print("Kapa 236, preverjenih parov", 236 * 235 // 2)
    models()
    grids("manj102.json", 64)
    grids("brez17.json", 76)
    critical(264, (469, 119))
    critical(265, (456, 109))
    print(
        "Vhodne kontrole so uspele. Popolnost seznamov in izključitve so ločeni koraki."
    )
