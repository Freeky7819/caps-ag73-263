"""Neodvisna kontrola popolnosti modelov skupnih celic in a(4).

Preveri maso orbit in popolnost navedenih 4D tipov. Ne preverja iskanja
dopolnitev v 6D. Glej MASA64.md in VERIGA.md.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations
from math import comb, prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
DATA = HERE.parents[1] / 'X-20261220-kape-zunaj' / 'rezultati'


def check(ok, *msg):
    if not ok:
        raise ValueError(msg)


# Neodvisno kodiranje točk in projektivnih smeri.
U = range(81)
digits = [tuple(x // 3**j % 3 for j in range(4)) for x in U]
A = [[sum((p+q) % 3 * 3**i for i, (p, q) in enumerate(zip(x, y)))
      for y in digits] for x in digits]
N = [A[x][x] for x in U]
C = [[N[A[x][y]] for y in U] for x in U]
dirs = [[sum(p*q for p, q in zip(digits[t], digits[x])) % 3 for x in U]
        for t in U if t < N[t]]
G = 81 * prod(81-3**j for j in range(4))
check(len(dirs) == 40)


def fetch():
    # Za vsako od zahtevanih mrež preberi vse modele in rede stabilizatorjev.
    wanted, _ = json.loads((HERE/'manj102.json').read_text('ascii'))
    records = {tuple(t): {} for t in wanted}
    check(len(records) == len(wanted) == 64)
    files = [(0, 'stik16', 16), (0, 'vecPP_rob', 17), (0, 'vecPP', 17),
             (0, 'vecPP', 18)]
    for a in range(17, 20):
        files.extend((k, f, a) for k, f in
                     [(0, 'stik40'), (0, 'dodatne40'), (1, 'vecPQ'), (2, 'qq40')])
    for k, f, a in files:
        for line in (DATA/f'{f}_{a}.txt').read_text('ascii').splitlines():
            hexcode, order, *v = line.split()
            key = (k, *map(int, v[:4]))
            check(key[1] == a and int(v[-1]) == 0, f, line)
            if key not in records:
                continue
            X = bytes(sorted(bytes.fromhex(hexcode)))
            check(len(set(X)) == len(X) == a and max(X) < 81)
            check(X not in records[key])
            records[key][X] = int(order)
    bank = {}
    for key, row in records.items():
        check(row and bank.setdefault(key[1], row) == row, key)
    check(set(bank) == {16, 17, 18, 19})
    return bank, len(records), sum(map(len, records.values()))


def colors(X):
    # Skozi točko preštej vse velikosti slojev, enako skozi par.
    single = {x: [] for x in X}
    pair = {(x, y): [] for x, y in combinations(X, 2)}
    hist = Counter()
    for u in dirs:
        L = [[], [], []]
        for x in X:
            L[u[x]].append(x)
        hist[tuple(sorted(map(len, L), reverse=True))] += 1
        for line in L:
            for x in line:
                single[x].append(len(line))
            for e in combinations(line, 2):
                pair[e].append(len(line))
    p = {}
    for (x, y), vec in pair.items():
        p[x, y] = p[y, x] = bytes(sorted(vec))
    singles = {x: bytes(sorted(v)) for x, v in single.items()}
    col = {x: (singles[x], tuple(sorted(p[x, y] for y in X if y != x))) for x in X}
    return hist, col, p


def span(S, v):
    return S + [A[i][v] for i in S] + [A[i][N[v]] for i in S]


def affine_count(X, Y, attr, other):
    # Slike od ene izbrane afine baze, brez predpostavk o kanonični legi.
    _, c, p = attr
    _, d, q = other
    freq = Counter(c.values())
    frame = [min(X, key=lambda x: freq[c[x]])]
    a = frame[0]
    F = [a]
    while len(F) < 81:
        cand = [x for x in X if x not in F]
        check(cand)
        def label(x):
            return c[x], tuple(p[x, y] for y in frame)
        mult = Counter(map(label, cand))
        b = min(cand, key=lambda x: mult[label(x)])
        frame.append(b)
        F = span(F, A[b][N[a]])
    check(len(frame) == 5 and len(set(F)) == 81)
    def extend(images, T):
        if len(images) == 5:
            return 1
        i = len(images)
        x = frame[i]
        total = 0
        for y in Y:
            if y in T or d[y] != c[x]:
                continue
            if any(p[x, h] != q[y, j] for h, j in zip(frame, images)):
                continue
            B = span(T, A[y][N[images[0]]])
            if all((F[z] in X) == (B[z] in Y) for z in range(len(T), len(B))):
                total += extend(images+[y], B)
        return total
    return sum(extend([b], [b]) for b in Y if d[b] == c[a])


def mass(bank):
    incidences = Counter()
    previous = None
    for a, row in sorted(bank.items()):
        signatures = defaultdict(list)
        count = extension = 0
        for X, g in row.items():
            unavailable = {C[x][y] for x, y in combinations(X, 2)}
            check(not set(X) & unavailable)
            attr = colors(X)
            code = tuple(sorted(attr[1].values()))
            for Y, other in signatures[code]:
                check(affine_count(X, Y, attr, other) == 0, 'ponovitev', a, X, Y)
            signatures[code].append((X, attr))
            k = affine_count(X, X, attr, attr)
            check(k > 0 and k == g and G % k == 0, 'stabilizator', a, X, g, k)
            weight = G // k
            count += weight
            extension += weight * (81-a-len(unavailable))
            if a == 16:
                for t, n in attr[0].items():
                    incidences[t] += n * weight
        if previous is not None:
            check(a*count == previous, 'razširitev', a, previous, count)
        print(a, 'razredov', len(row), 'kap', count, 'razširitev', extension, flush=True)
        previous = extension
    return incidences


def norm(X):
    return min(bytes(sorted(A[x][N[t]] for x in X)) for t in X)


def caps3():
    # Vse kape do translacije v 27 točkah. Brez vnaprej dane zgornje meje.
    groups = defaultdict(set)
    def visit(X, free):
        if len(X) >= 6:
            groups[len(X)].add(norm(X))
        while len(X)+len(free) >= 6 and free:
            x = free.pop()
            visit(X+(x,), free - {C[x][y] for y in X})
    visit((0,), set(range(1, 27)))
    check(set(groups) == {6, 7, 8, 9})
    return groups


def orbits(pool):
    # Te obrnljive linearne preslikave smejo generirati tudi samo podgrupo.
    images = []
    for i in range(27):
        a,b,c,_ = digits[i]
        images.append((b+3*c+9*a, b+3*a+9*c, (-a)%3+3*b+9*c, (a+b)%3+3*b+9*c))
    maps = list(zip(*images))
    for f in maps:
        check(len(set(f)) == 27 and all(f[A[x][y]] == A[f[x]][f[y]]
               for x in range(27) for y in range(27)))
    left = pool.copy()
    while left:
        first = min(left)
        left.remove(first)
        reached = [first]
        for x in reached:
            for f in maps:
                z = norm([f[i] for i in x])
                check(z in pool)
                if z in left:
                    reached.append(z)
                    left.remove(z)
        yield first, len(reached)


def census(incidences):
    groups = caps3()
    tested = 0
    for s in range(9, 5, -1):
        for t in range(s, -1, -1):
            r = 16-s-t
            if r < 0 or r > t:
                continue
            # Povprečje H po 40 smereh je -70.
            if (3*s-16)*(3*t-16)*(3*r-16) > -70:
                continue
            check(t >= 6 and r <= 3)
            total = 0
            for X, weight in orbits(groups[s]):
                for Y in groups[t]:
                    Z = set(range(27)) - {C[x][y] for x in X for y in Y}
                    num = comb(len(Z), r)
                    if r == 3:
                        num -= sum(C[x][y] in Z and C[x][y] > y
                                   for x, y in combinations(sorted(Z), 2))
                    total += weight*num
            p = (s,t,r)
            predicted = 40 * len(set(permutations(p))) * 27**2 * total
            check(incidences[p] == predicted, p, incidences[p], predicted)
            print(p, predicted)
            tested += 1
    check(tested == 7)


def complete(bank):
    # Vsaka 20 vsebuje 19. Vse 19 so v isti orbiti in imajo po eno dopolnitev.
    check(len(bank[19]) == 1)
    X, = bank[19]
    free = set(U)-set(X)-{C[x][y] for x,y in combinations(X, 2)}
    check(len(free) == 1)
    Y = bytes(sorted(set(X) | free))
    forbidden = {C[x][y] for x,y in combinations(Y, 2)}
    check(not (set(Y) & forbidden) and len(Y)+len(forbidden) == 81)
    points = (HERE / 'kapa20.txt').read_text('ascii').splitlines()
    check(all(len(x) == 4 and set(x) <= set('012') for x in points))
    check(bytes(sorted(int(x, 3) for x in points)) == Y)
    attr = colors(Y)
    h = affine_count(Y, Y, attr, attr)
    check(h > 0 and G % h == 0 and h == len(Y)*bank[19][X])
    print('model', Y.hex(), 'stabilizator', h, 'kap', G//h)
    print('a(4) =', len(Y))


def verify():
    bank, n, blocks = fetch()
    census(mass(bank))
    complete(bank)
    print('Pokritje skupnih celic', n, 'mrež', blocks, 'blokov. Brez 6D iskanja.')


if __name__ == '__main__':
    verify()
