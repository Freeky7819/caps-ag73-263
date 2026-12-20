"""Preveri štirinajst primerov pri oddaljeni 101-kapi."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cena102 import verify, fixed, m, layouts, rows_allowed, sorted3, others, make
from math import comb
from itertools import product


def rows101(t, mode, lim):
    allowed = {p for p in m.profiles(101, 45)}
    for X in layouts(t, mode, allowed):
        if any(
            sorted3(q) not in rows_allowed(t[i], mode if i == 0 else "")
            for i, q in enumerate(X)
            if t[i] in (41, 42)
        ):
            continue
        if mode == "delta" and sorted3(X[1]) not in m.DELTA:
            continue
        if any(
            (n := sum(w)) >= 41
            and (
                n <= 42
                and sorted3(w) not in rows_allowed(n)
                or any(r >= 42 and h >= lim for r, h in zip(t, w))
            )
            for W in others(X)
            for w in W
        ):
            continue
        E, L = make(t, mode, X, ())
        if sum(n % 3 != 0 for n in t) >= 2:
            delta, I, C, Q, U0 = fixed(t, X)
            for i, h in enumerate(I):
                r5, _, r6, m1 = U0[i * 6 : i * 6 + 4]
                L.extend([r5, r6, m1, (t[i % 3] // 2) * (81 - h) - r5, h, 81 - h])
        if mode == "delta":
            x, y, z = X
            E += m.entries(y, 5, "delta")[2:]
            s1 = (x[1] - x[2]) % 3
            s2 = (y[1] - y[2]) % 3
            n = 17
            for i, k in product(range(3), repeat=2):
                g = (2 * (z[1] - z[2]) + i * s1 + k * s2) % 3
                h = z[g]
                H = 121 * h - 40 * n
                r5 = 363 * comb(h, 2) - 39 * comb(n, 2) - (n - 1) * H
                T = 121 * sum(x[j] * y[(-g - j) % 3] for j in range(3)) - 40 * 42 * 42
                L.extend([r5, 8 * (81 - H) - r5, T, 42 * (81 - H) - T, H, 81 - H])
        yield X, E, L


def targets():
    for b in (45, 44, 43, 42, 41):
        for a in range(45, max(b, 43 if b == 41 else 42) - 1, -1):
            for mode in m.fullmode(a):
                yield (a, b, 101 - a - b), mode


if __name__ == "__main__":
    verify(targets, rows101, "cena101.json")
    print("Oddaljena 101 ima b<=41, pri a>=43 celo b<=40, ob vhodih v STO_ENA.md.")
