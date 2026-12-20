"""Izjemni 42-sloj proti P brez do treh točk in proti drugemu izjemnemu sloju."""

from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import subprocess

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lega41 import A, N, matrix, group, check, test
from stars import V
from face import DELTA, vec, dot
from spomin import auto, injections


def gen(f):
    Y = bytes(sorted(A[N[27]][x] for x in DELTA))
    G = group(Y)
    planes = [set(x for x in V if not dot(vec(d), vec(x))) for d in V if d < N[d]]
    U = max(planes, key=lambda H: sum(all(g[x] in H for x in H) for g in G))
    G = [g for g in G if all(g[x] in U for x in U)]
    _, i, j = max(
        (len({(g[a], g[b]) for g in G}), a, b)
        for a in U
        if a
        for b in U
        if b and b not in (a, N[a])
    )
    basis = [i, j]
    for x in sorted(U):
        if x not in matrix(basis):
            basis.append(x)
    basis.append(next(x for x in V if x not in U))
    back = matrix(basis)
    B = [back.index(x) for x in Y]
    order = sorted({(back.index(g[i]), back.index(g[j])) for g in G} - {(1, 3)})
    print(len(order), len(set(B) & set(range(81))), flush=True)
    from stars import P

    f.write(bytes(P) + bytes(B) + bytes([len(order)]))
    for a, b in order:
        f.write(bytes([a, b]))
    G = auto()
    tab = [bytearray(243) for _ in V]
    d = 0
    for a in range(1, 243):
        for b in range(1, 243):
            if b in (a, N[a]) or tab[a][b]:
                continue
            d += 1
            for g in G:
                tab[g[a]][g[b]] = d
    check(
        all(
            tab[g[a]][g[b]] == tab[a][b]
            for a in range(1, 243)
            for b in range(1, 243)
            if b not in (a, N[a])
            for g in G
        )
    )
    print(d, flush=True)
    for r in tab:
        f.write(r)
    n = 0
    for v in injections(G):
        f.write(v)
        n += 1
    print(n, flush=True)
    check(n == 4077216)


def run():
    if len(sys.argv) != 4:
        raise SystemExit("izjemna.py LEGA41_EXE IZJEMNA_EXE 98|99|100")
    m = int(sys.argv[3])
    check(98 <= m <= 100)
    x, y = [Path(u).resolve(strict=True) for u in sys.argv[1:3]]
    Z = bytes(sorted(A[N[27]][t] for t in DELTA))
    test(x, Z, DELTA, 1, m)
    with TemporaryDirectory() as d:
        p = Path(d) / "vh.bin"
        with p.open("wb") as f:
            gen(f)
        out = subprocess.check_output([str(y), str(p), str(m)])
        a, b, c, t, w, e = map(int, out.split())
        check(
            a == 4077216
            and a >= b > 0
            and c == 162 * b
            and c >= t >= 0
            and w >= t
            and e == 0
        )
        print(a, b, c, t, w, e)
    print("PASS")


if __name__ == "__main__":
    run()
