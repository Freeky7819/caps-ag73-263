"""Neposredna geometrija preostalih parov po par41.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from modeli import A, N, bank41, labels, basis, check, matrix
from tagged import proj, LABEL
from collections import Counter
from par41 import H, verify


def group(X):
    col = labels(X)
    fr, back = basis(X, col)
    probes = [[z for z in X if back[z] < 3**i] for i in range(1, 6)]
    options = [[y for y in X if col[y] == col[x]] for x in fr]

    def visit(span, idx):
        for y in options[idx]:
            if y in span:
                continue
            L = span + [A[y][k] for k in span] + [A[N[y]][k] for k in span]
            if any(col.get(L[back[z]]) != col[z] for z in probes[idx]):
                continue
            if idx == 4:
                g = bytes(L[k] for k in back)
                check(
                    len(set(g)) == 243
                    and matrix([g[3**i] for i in range(5)]) == list(g)
                    and bytes(sorted(g[x] for x in X)) == X
                )
                yield g
            else:
                yield from visit(L, idx + 1)

    return list(visit([0], 0))


from face import faces
from subprocess import check_output


def test(exe, A0, B0, n, target=None):
    check(len(A0) == len(B0) == (41 if target is None else 42))
    shape = [18, 18, 5] if target is None else [20, 16, 6]
    G = group(A0)
    rows = next(F for F in faces(B0) if list(map(len, F)) == shape)
    pairs = [
        (a, b)
        for a in range(1, 243)
        for b in range(1, 243)
        if b != a and b != N[a] and (a, b) == min((g[a], g[b]) for g in G)
    ]
    check(len(pairs) > 0 and bytes(range(243)) in G)
    # Neposredno preveri pokritje vseh neodvisnih parov.
    cover = {(g[a], g[b]) for a, b in pairs for g in G}
    check(
        cover
        == {
            (a, b) for a in range(1, 243) for b in range(1, 243) if b != a and b != N[a]
        }
    )
    lines = [A0, *[[len(y)] + sorted(y) for y in rows], *pairs]
    buf = "".join(" ".join(map(str, y)) + "\n" for y in lines)
    data = (
        check_output(
            [str(exe), str(n)] + ([] if target is None else [str(target)]),
            input=buf.encode("ascii"),
        )
        .decode("ascii")
        .splitlines()
    )
    stats = [list(map(int, y.split())) for y in data]
    check(len(stats) == len(pairs))
    for a, b, c, d, e, f, g in stats:
        check(
            a == 234 * 216
            and a >= b >= c >= d >= 0
            and e == 162 * d
            and f == 0
            and 0 <= g <= e
            and (target == 98 or g == 0)
        )
    print(len(G), len(pairs), *[sum(t) for t in zip(*stats)], flush=True)


def run():
    if len(sys.argv) not in (2, 3):
        raise SystemExit("lega41.py EXE [1..16]")
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    check(1 <= n <= 16)
    exe = Path(sys.argv[1]).resolve(strict=True)
    todo = verify()
    print("Izjeme", todo, flush=True)
    bank = bank41()
    lookup = {}
    for X in bank:
        hist = Counter(LABEL[q] for q in proj(X))
        check(hist in H)
        lookup.setdefault(H.index(hist), []).append(X)
    for i, j, h in todo:
        if i == 2:
            i, j = j, i
        (x,) = lookup[i]
        (y,) = lookup[j]
        print(i, j, h, flush=True)
        test(exe, x, y, n)
    print("PASS")


if __name__ == "__main__":
    run()
