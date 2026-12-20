"""Merilo za histogram dejanske 103-kape. Glej odvisnosti v REZULTATI.md."""

from pathlib import Path
from itertools import combinations
from collections import Counter
import sys

astra = Path(__file__).resolve().parents[2] / "X-20261219-kape-kompas" / "astra"
sys.path.insert(0, str(astra))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from histogrami import A, P, DOT, NEG, check
from naboj import ones
from obnovi import recover, measure, deficit


def sign(p):
    a, b, c = p
    return b >= 42 or (a >= 43 and b >= 40)


def signs103(hist):
    """Število smeri z znakom. Predpostavka je histogram prave 103-kape."""
    check(sum(hist.values()) == 364)
    for (a, b, c), n in hist.items():
        check(45 >= a >= b >= c >= 0 and a + b + c == 103 and type(n) is int and n >= 0)
    return sum(n for p, n in hist.items() if sign(p))


def run():
    U = [DOT[v] for v in P if Counter(DOT[v][x] for x in A) == {0: 22, 1: 45, 2: 45}]
    check(
        len(U) == 56
        and len(set(A)) == 112
        and all(sum(d[x] == 0 for d in U) == 11 for x in A)
    )
    pairs = Counter(
        (
            y == NEG[x],
            sum(d[x] == d[y] == 0 for d in U),
            sum(d[x] + d[y] == 3 for d in U),
        )
        for x, y in combinations(A, 2)
    )
    print(pairs)
    check(pairs == {(True, 11, 45): 56, (False, 2, 18): 6160})
    for u in range(10):
        for i in range((9 - u) // 2 + 1):
            j = 9 - u - i
            z = (45 - i, 45 - j, 22 - u)
            check(-60 + 4 * u + 16 * (u * (u - 1) // 2) + 3 * i * j <= 552 * sign(z))
    for t in range(5):
        check(
            -60 * 56 + 4 * 99 + 16 * (72 + 9 * t) + 3 * (648 + 27 * t)
            == 132 + 225 * t
            > 0
        )
    out = ones()[1]
    check(len(out) == 18 and min(map(signs103, out)) > 0)
    print("Zunanja točka, znaki", list(map(signs103, out)))
    possible = {p for h in out for p in h if sign(p)}
    check(possible == {(43, 41, 19), (44, 41, 18), (45, 41, 17)})
    check(all(deficit(h) == 90 for h in out))
    print("Možni znaki z zunanjo točko", sorted(possible))
    for f in sorted(astra.glob("energija103*.txt")):
        K = {int(x, 3) for x in f.read_text("ascii").splitlines()}
        check(len(K) == 103)
        h, _ = measure(K)
        M = recover(K)
        check(M is not None and K <= M and deficit(h) == 99 and signs103(h) > 0)
        print(f.name, signs103(h), {p: n for p, n in h.items() if sign(p)})
    print("PASS")


if __name__ == "__main__":
    run()
