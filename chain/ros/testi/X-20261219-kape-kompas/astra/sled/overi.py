"""Preizkus, kaj je zamenljivo v zadnjem koraku U (MAJHNI, 5f11a86e).

Iz mape astra za celoten preizkus: python -I -S -B -X utf8 sled/overi.py
S stikalom --price preverimo samo protiuteži na majhnih seznamih mrež.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASTRA = HERE.parent
sys.path.insert(0, str(ASTRA))

import majhni as u
import ista

v, m, check = u.v, u.v.m, u.check
T, U, V, W = u.K
P = m.profiles(265, 112)
critical = set(m.critical(265, 112, 7, P))
bad = {t for t in P if t[0] > 103 or (t in critical and t[0] >= 103)} | {T}
X_ROWS = [x for x in v.D if x[1] <= 40]
UNIT = [u.price([int(i == j) for j in range(66)]) for i in range(66)]
TEN = [*range(9), 66]


def views(grid, wide=False):
    """Prva mreža in vsi drugi pogledi U v istem šopu. None pomeni izločitev."""
    x, y, z = grid
    out = [grid]
    for j in range(3):
        q = [(x[i], y[(i+j) % 3], z[(i-j) % 3]) for i in range(3)]
        q.sort(key=sum, reverse=True)
        t = tuple(map(sum, q))
        if (t == U or (not wide and t in (V, W))) and not u.vrh265.allowed(*q[0]):
            return None
        if t == U:
            if not u.valid(q[0], q[1]):
                return None
            out.append(q)
    return out


def accepted(grid, wide=False):
    """Pri posamezni priči preveri tudi vse pogoje pred klicem views."""
    check(len(grid) == 3 and all(len(row) == 3 for row in grid))
    check(all(type(z) is int and 0 <= z <= 45 for row in grid for z in row))
    check(tuple(map(sum, grid)) == U)
    x, y, z = grid
    check(x in X_ROWS and u.valid(x, y))
    b = m.sort(y)
    check(y == b or (b[0] > b[1] > b[2] and y == b[::-1]))
    for j in range(3):
        sums = []
        for i in range(3):
            a, b, c = x[i], y[(i+j) % 3], z[(i-j) % 3]
            check(a+b+c <= 103 if wide else c in v.rule102(6, a, b))
            sums.append(a+b+c)
        check(m.sort(sums) in P and m.sort(sums) not in bad)
    q = views(grid, wide)
    check(q is not None)
    return q


def variance(q):
    return len(q) * (62*203 + 364*sum(265*a[2][2]-62**2 for a in q[1:]))


def features(q, single=False):
    """Prvih 66 koordinat odčitamo z enotskimi utežmi iz izvornega programa."""
    local = [q[0]] * len(q) if single else q
    return [sum(fn(a) for a in local) for fn in UNIT] + [variance(q)]


def witnesses(data):
    names = ['brez_variance', 'en_pogled', 'brez_X', 'sirse'] + [str(i) for i in range(9)]
    check(set(data) == set(names))
    members, extra = set(), set()
    for name in names:
        cols = list(range(67))
        if name == 'brez_variance':
            cols.remove(66)
        elif name == 'brez_X':
            cols.remove(7)
        elif name == 'sirse':
            cols = TEN
        elif name != 'en_pogled':
            cols = [i for i in TEN if i != int(name)]
        total = [0]*67
        seen = set()
        for w, matrix in data[name]:
            check(type(w) is int and w > 0)
            grid = tuple(map(tuple, matrix))
            q = accepted(grid, wide=(name == 'sirse'))
            check(grid not in seen)
            seen.add(grid)
            a = features(q, single=(name == 'en_pogled'))
            total = [s + w*t for s, t in zip(total, a, strict=True)]
        check(seen and all(total[i] == 0 if i < 7 else total[i] >= 0 for i in cols))
        if name == 'brez_variance':
            check(total[66] < 0)
        if name == 'brez_X':
            check(total[7] < 0)
        if name == 'sirse':
            check(total[65] < 0)
        (extra if name == 'sirse' else members).update(seen)
        print('Priča', name, 'mrež', len(seen), 'enačb', sum(i < 7 for i in cols),
              'neenakosti', sum(i >= 7 for i in cols))
    print('Različnih mrež v ožjih pričah', len(members), 'v širši', len(extra))
    return members, extra


def replay_u(weights, members):
    """Generiranje iz meja.grids, vse mreže kakor pri majhni.verify."""
    count, old, coeff = json.loads((ASTRA/'majhni.json').read_text('ascii'))
    check(coeff == [[1, 1, 418]])
    check(len(weights) == 10 and all(type(x) is int and x for x in weights))
    check(min(weights[7:]) > 0)
    original = u.price(old)
    simple = u.price(weights[:9]+[0]*57)
    no_points = u.price(old[:9]+[0]*54+old[63:])
    check(old[63:65] == [0, 0])
    cases = ['polni', 'brez variance', 'le izbrani pogled', 'brez točk', 'brez forme', 'deset']
    counts = [0]*len(cases)
    peaks = [None]*len(cases)
    hist = [0]*5
    pending = set(members)

    def evaluate(grid):
        q = views(grid)
        if q is None:
            return None
        pending.discard(grid)
        k = len(q)
        hist[k] += 1
        g = variance(q)
        s0 = original(grid)
        total = s0
        small = short = form = 0
        for j, a in enumerate(q):
            if j:
                total += original(a)
            small += no_points(a)
            short += simple(a)
            h, b, c = a[0]
            I = int((b-c) % 3 == 0)
            form += old[65]*(728*I+1-1092*I*int(h % 3 == 1))
        add = coeff[0][2]*g
        values = (total+add, total, k*s0+add, small+add, total+add-form, short+weights[9]*g)
        for i, val in enumerate(values):
            counts[i] += val >= 0
            if peaks[i] is None or val > peaks[i]:
                peaks[i] = val
        return values[-1]

    def extension(t, mode, rows):
        rows[0] = X_ROWS
        rows[1] = [y for y in rows[1] if y[1] <= 41 and (y[0] <= 42 or y[1] <= 39)]
        return rows, evaluate, 0, 0

    n, mx = m.grids(U, ('any',)*3, 6, 'base', [0]*7, bad, {}, rule=v.rule102,
                    extension=extension, prune_empty=True)
    check(not pending and n == count == sum(hist) == 1498660 and mx == peaks[-1] < 0)
    check(hist[1:] == [1485390, 13257, 13, 0])
    print('Mreže U', n, 'po številu pogledov', hist[1:])
    for name, num, top in zip(cases, counts, peaks, strict=True):
        print(name, 'nenegativnih', num, 'maksimum', top)
    check(counts == [0, 113, 70, 10, 10, 0] and peaks[0] == -4680741)
    check(peaks[-1] == -19010453)
    print('U brez T ob vhodih MAJHNI odpade. Vseh deset izbranih členov je potrebnih znotraj te izbire.')


def replay_wide(ten, eleven, members):
    """Model MALI iz #267, 9b9a4b73. Enako urejanje, manj geometrijskih pogojev."""
    check(len(eleven) == 11 and all(type(x) is int and x for x in eleven))
    check(min(eleven[7:]) > 0)
    old = u.price(ten[:9]+[0]*57)
    new = u.price(eleven[:9]+[0]*56+eleven[9:10])
    pending = set(members)
    hist = [0]*5
    misses = 0

    def evaluate(grid):
        nonlocal misses
        q = views(grid, wide=True)
        if q is None:
            return None
        pending.discard(grid)
        hist[len(q)] += 1
        g = variance(q)
        if sum(map(old, q)) + ten[-1]*g >= 0:
            misses += 1
        return sum(map(new, q)) + eleven[-1]*g

    def extension(t, mode, rows):
        rows[0] = X_ROWS
        rows[1] = [y for y in rows[1] if y[1] <= 41 and (y[0] <= 42 or y[1] <= 39)]
        return rows, evaluate, 0, 0

    def limit(d, x, y):
        return range(1+min(45, 103-x-y))

    n, mx = m.grids(U, ('any',)*3, 6, 'base', [0]*7, bad, {}, rule=limit,
                    extension=extension, prune_empty=True)
    check(not pending and n == sum(hist) == 1777266 and mx < 0)
    check(hist[1:] == [1762883, 14370, 13, 0])
    check(misses == 24 and mx == -4460394)
    print('Širše mreže U', n, 'po številu pogledov', hist[1:])
    print('Stara deseterica nenegativnih', misses, 'nova enajsterica maksimum', mx)


def replay_echo():
    """Za pet profilov iz ISTA izklopi samo pogoj echo. Uteži ostanejo iste."""
    m.regime(False, True)
    forbidden, C = v.init(265)
    forbidden.update(q for q in P if q[1] >= 103)
    rows = json.loads((ASTRA/'ista.json').read_text('ascii'))
    seen = 0
    for p in C:
        if p in forbidden or p[0] != 112:
            continue
        r = rows.pop(0)
        check(tuple(r[0]) == p and r[1] == 'hill' and r[7] == 'echo')
        result = v.calculate(r, forbidden, npoints=265, echo=ista.echo)
        check(result[-1] < 0)
        r[8] = r[4]
        try:
            v.calculate(r, forbidden, npoints=265, echo=lambda grid, k: True)
        except ValueError as ex:
            profile, modes, x, y, z, val = ex.args[0]
            check(profile == p and modes == ('hill', 'any', 'any') and val >= 0)
            check(not ista.echo((x, y, z), 0))
            if seen == 0:
                check((x, y, z) == ((45,45,22), (45,42,15), (22,15,14)))
            print(p, 'z odbojem največ', result[-1], 'brez odboja primer', x, y, z, val)
            seen += 1
        else:
            raise ValueError('Pričakovan je protiprimer za nespremenjene uteži.')
        forbidden.add(p)
    check(seen == 5)


def main():
    check(sys.argv[1:] in ([], ['--price'], ['--odboj']))
    if sys.argv[1:] == ['--odboj']:
        replay_echo()
        return
    cert = json.loads((HERE/'potrdilo.json').read_text('ascii'))
    members, extra = witnesses(cert['price'])
    if len(sys.argv) == 1:
        replay_u(cert['utezi'], members)
        replay_wide(cert['utezi'], cert['sirsa_cena'], extra)
        replay_echo()


if __name__ == '__main__':
    main()
