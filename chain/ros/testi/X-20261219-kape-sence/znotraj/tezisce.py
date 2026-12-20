"""Deset profilov 40-kape. Dokaz in nadzorni primer samo s celimi števili."""

from itertools import product
from math import comb
from collections import Counter


def check(test):
    if not test:
        raise ValueError("neveljaven sklep")


def weights(z):
    h = next(
        a
        for a, b, c in ((z[0], z[1], z[2]), (z[1], z[2], z[0]), (z[2], z[0], z[1]))
        if (b - c) % 3 == 0
    )
    q = (40 - h) % 3
    return (
        1,
        h,
        int(q == 1),
        int(q == 2),
        sum(comb(t, 2) for t in z),
        sum(comb(t, 3) for t in z),
    )


def inner(a, b):
    return sum(i * j for i, j in zip(a, b, strict=True))


def run():
    profiles = [
        (a, b, 40 - a - b)
        for a in range(16, 13, -1)
        for b in range(a, 0, -1)
        if b >= 40 - a - b >= 0
    ]
    check(len(profiles) == 10)
    W = (
        (3805, 0, 3, 7, -23, 2),
        (2065, -2, -7, -9, -12, 1),
        (34634, -8, -18, 6, -208, 18),
    )
    for z in profiles:
        v = weights(z)
        cost = [inner(v, w) for w in W]
        delta = (16 - v[1]) * (1 - v[2] - v[3])
        check(min(cost[:2]) >= 0 and cost[2] >= 9 * delta)
        print(z, v[1], cost, delta)

    def target(f, g, e=0):
        return 121, 1600 + 81 * e, f, g, 40 * comb(40, 2), 13 * comb(40, 3)

    # Pokritje vseh diagonalnih oblik, tudi degeneriranih.
    leftovers = set()
    for a in range(6):
        for b in range(6 - a):
            coeff = (1,) * a + (2,) * b + (0,) * (5 - a - b)
            C = Counter(
                inner(coeff, tuple(i * i for i in v)) % 3
                for v in product(range(3), repeat=5)
            )
            f, g = C[1] // 2, C[2] // 2
            for e in range(2):
                v = target(f, g, e)
                if min(inner(v, w) for w in W) < 0:
                    continue
                leftovers.add((a, b, f, g, e))
                check(inner(v, W[2]) == 72)
                U = [
                    x
                    for x in product(range(3), repeat=5)
                    if not inner(coeff, tuple(i * i for i in x)) % 3
                ]
                # Radikal z eno dodatno izotropno smerjo.
                u = next(x for x in U if any(x[: a + b]))
                normals = [
                    tuple(t * y % 3 for y in u[: a + b]) + z
                    for t in range(3)
                    for z in product(range(3), repeat=5 - a - b)
                ]
                check(len(set(normals)) == 27 and set(normals) <= set(U))
    check(leftovers == {(1, 2, 27, 54, 0), (3, 0, 27, 54, 0)})
    print("Preostanek pred skupnim prerezom", sorted(leftovers))
    fake = (94, 116, 0, 0, 0, 4, 76, 0, 5, 68)
    check(
        all(
            inner(fake, v) == 3 * w
            for v, w in zip(zip(*map(weights, profiles)), target(27, 54), strict=True)
        )
    )
    check(13 * 16 - (4 * 40 + 9 * 4) > 8)
    print(
        "Racionalna priča za sprostitev preverjena. Primanjkljaj največ 8 in vsaj 12. PASS"
    )


if __name__ == "__main__":
    run()
