"""Rekonstrukcija bližnje 112-kape pri 99 do 112 točkah. Oznake iz geometry.py."""

import sys
from itertools import combinations
from pathlib import Path
from collections import Counter

astra = Path(__file__).resolve().parents[2] / "X-20261219-kape-kompas" / "astra"
sys.path.insert(0, str(astra))
from histogrami import A, P, DOT, ALL, NEG, ADD, check


def cap(K):
    return all(NEG[ADD[x][y]] not in K for x, y in combinations(K, 2))


def measure(K):
    small = []
    hist = Counter()
    for v in P:
        d = DOT[v]
        counts = [0, 0, 0]
        for x in K:
            counts[d[x]] += 1
        hist[tuple(sorted(counts, reverse=True))] += 1
        small.extend((v, i) for i, c in enumerate(counts) if c <= 22)
    return hist, small


def recover(K):
    """Vrne edino 112-kapo s presekom vsaj 84 ali None. Vhod je množica števil 0..728."""
    check(
        99 <= len(K) <= 112
        and all(type(x) is int and x in ALL for x in K)
        and len(set(K)) == len(K)
        and cap(set(K))
    )
    _, small = measure(K)
    if len(small) != 56:
        return None
    M = {x for x in ALL if sum(DOT[v][x] == i for v, i in small) == 11}
    return M if len(M) == 112 and len(M.intersection(K)) >= 84 and cap(M) else None


def deficit(hist):
    return sum(max(0, 22 - c) * n for (_, _, c), n in hist.items())


def run():
    M = set(A)
    hist, U = measure(M)
    check(len(M) == 112 and cap(M) and hist == {(45, 45, 22): 56, (40, 36, 36): 308})
    check(all(i == 0 for _, i in U))
    incidence = [sum(DOT[v][x] == i for v, i in U) for x in ALL]
    check(incidence == [56 if x == 0 else 11 if x in M else 20 for x in ALL])
    print("Sloji", hist, "incidence", Counter(incidence))
    sec = [[] for _ in ALL]
    for x, y in combinations(M, 2):
        sec[NEG[ADD[x][y]]].append((x, y))
    check(len(sec[0]) == 56)
    spec = {v for v, i in U}
    small = normal = 0
    for z in set(ALL) - M - {0}:
        check(len(sec[z]) == 10)
        for v in P:
            d = DOT[v]
            if v in spec and d[z] != 0:
                continue
            cnt = sum(d[x] == d[y] == d[z] for x, y in sec[z])
            check(cnt >= 1)
            if v in spec:
                small += 1
            else:
                normal += 1
    print("Preverjeni pari zunanje točke in smeri", small, normal)
    # Kontrole z različnimi premiki, s središčem v nič in zunaj nje.
    for n in range(99, 113):
        tr = ADD[37 * (n - 99)]
        X = {tr[x] for x in A[:n]}
        check(recover(X) == {tr[x] for x in M})
        check(deficit(measure(X)[0]) == 11 * (112 - n))
    for line in (astra / "razredi.txt").read_text("ascii").splitlines():
        n, y, k, *s = map(int, line.split())
        if n != 103:
            continue
        X = M - set(s)
        for size in range(103, 98, -1):
            K = X | {y}
            check(len(K) == size and recover(K) == M)
            check(deficit(measure(K)[0]) == 11 * (112 - size) - 9)
            X.remove(min(X))
    print("Rekonstrukcija 99..112 in kontrole z zunanjimi točkami. PASS")


if __name__ == "__main__":
    run()
