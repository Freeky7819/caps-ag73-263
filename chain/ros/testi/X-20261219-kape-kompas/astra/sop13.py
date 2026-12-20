"""Neposredni preizkus 13 smeri. Samo isti_objekt.json in standardna knjižnica."""
from itertools import product, combinations
from pathlib import Path
import json

C = json.loads(Path(__file__).with_name('isti_objekt.json').read_text('utf8'))


def check(ok):
    if not ok:
        raise ValueError('Neveljaven certifikat')


def dot(a, b):
    return sum(i*j for i, j in zip(a, b)) % 3


def lin(c, B):
    return tuple(dot(c, r) for r in zip(*B))


def neg(x):
    return tuple(-i % 3 for i in x)


def dirs(n):
    return [x for x in product(range(3), repeat=n) if x < neg(x)]


def cap(X, size):
    check(len(X) == size)
    check(all(neg(lin((1, 1), (a, b))) not in X for a, b in combinations(X, 2)))


def h(d, X):
    r = [dot(d, x) for x in X]
    return tuple(r.count(i) for i in range(3))


def run():
    V = list(product(range(3), repeat=6))
    def pts(indices):
        check(len(set(indices)) == len(indices) and all(0 <= i < len(V) for i in indices))
        return {V[i] for i in indices}

    A, y = pts(C['A']), V[C['y']]
    cap(A, 112)
    check(y not in A and C['dimension'] == 6)
    for m in C['models']:
        X = pts(m['X'])
        cap(X, 101)
        check(X == (A - pts(m['D'])) | {y} and len(m['D']) == 12)
    X = pts(C['models'][0]['X'])
    copies = [X]
    for g in C['maps']:
        B = [V[i] for i in g]
        check(len(B) == 6 and len({lin(x, B) for x in V}) == 729)
        check({lin(x, B) for x in A} == A and lin(y, B) == y)
        copies.append({lin(x, B) for x in X})
    check(len(copies) == 3)
    B = tuple(V[i] for i in C['fixed_basis'])
    R = dirs(3)
    check(len(B) == 3 and len({lin(r, B) for r in product(range(3), repeat=3)}) == 27)
    e = (1, 0, 0)
    check(dot(y, B[0]) == 0 and h(B[0], A)[1] == h(B[0], A)[2])
    profiles = [{r: h(lin(r, B), Z) for r in R} for Z in copies]
    F = profiles[0].copy()
    a, b, c = F[e]
    F[e] = a, c, b
    print('Baza', C['fixed_basis'], 'prvi profil', (a, b, c), 'spremenjen v', F[e])
    # Vsaka ravnina normal je ortogonalni komplement neke smeri v koordinatah baze.
    lines = [{r for r in R if dot(r, n) == 0} for n in R]
    check(len({frozenset(L) for L in lines}) == len(R) == 13)
    check(all(len(L) == 4 for L in lines))
    check(all(len(L & M) == 1 for L, M in combinations(lines, 2)))
    witnesses = []
    for L in lines:
        W = [i for i, H in enumerate(profiles) if all(H[r] == F[r] for r in L)]
        check(W)
        witnesses.append(min(W))
    print('Priče vseh šopov po vrstnem redu normal', witnesses)
    # Neposredno preveri, da imajo vsi šopi tudi prave skupne tabele 3 x 3.
    for L, i in zip(lines, witnesses):
        p, q = sorted(L)[:2]
        for z in product(range(3), repeat=2):
            s = 0
            for t in dirs(2):
                r = lin(t, (p, q))
                level = dot(t, z)
                s += F[r][level] if r in F else F[neg(r)][-level % 3]
            cnt = sum((dot(lin(p, B), x), dot(lin(q, B), x)) == z for x in copies[i])
            check(s == 101 + 3*cnt)
    # V 3D ima vsaka točka zunaj vlakna natanko štiri normale, ki jo štejejo.
    z = tuple(C['point'])
    check(z == (1, 0, 0))
    n = sum(tuple(dot(r, x) for r in B) == z for x in X)
    s0 = sum(profiles[0][r][dot(r, z)] for r in R)
    s = sum(F[r][dot(r, z)] for r in R)
    check(s0 == 4*101 + 9*n and (s - 4*101) % 9 != 0)
    print('Vlakno', z, 'prej', n, 'zdaj bi moralo veljati 9 n =', s, '- 404 =', s-404)
    print('Skupne celoštevilske realizacije ni.')


if __name__ == '__main__':
    run()
