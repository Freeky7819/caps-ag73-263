"""Dvojna in enojna vlakna oddaljene 102-kape."""

from pathlib import Path
import sys
from itertools import product

sys.path.insert(0, str(Path(__file__).resolve().parent))
from krog264 import check, profiles, vh

R = range(3)
W = (-848270392, -46065168, -56785158, -104601496, -41580180, 2082192, 38656546367)


P40 = (-1636804972, -22439174, -273948874, -661375661, -17943627,
       1391363, 2547829355, 99383850935)


def stetje(d, cena=W):
    f = 102-2*d
    count = 0
    top = None
    for p in profiles(d, 20):
        for a in range(f+1):
            for b in range(f-a+1):
                q = (a, b, f-a-b)
                x = tuple(2*u+v for u, v in zip(p, q))
                if max(x) > 42 or sum(i >= 41 for i in x) > 1:
                    continue
                v, h = vh(p)
                w, k = vh(q)
                scalar = 3*sum(u*z for u, z in zip(p, q))-d*f
                mixed = 3*sum(p[i]*p[j]*q[(-i-j) % 3] for i, j in product(R, repeat=2))-d*d*f
                values = [121*v-d*(243-d)//2, 121*h-d*(243-d*d),
                          121*w-f*(243-f)//2, 121*scalar+d*f, 121*mixed+d*d*f,
                          121*k-f*(243-f*f), 1-121*(max(x) >= 41)]
                if cena == P40:
                    if (x[1]-x[0]) % 3:
                        continue
                    values.append(121*(x.count(40) == 2)-47)
                score = sum(t*c for t, c in zip(values, cena, strict=True))
                count += 1
                if top is None or score > top:
                    top = score
    return count, top


def run():
    check(min(W[5:]) >= 0)
    for d in range(35, 46):
        count, top = stetje(d)
        print(d, count, top)
        check(count > 0 and top < 0)
    check(min(P40[5:]) >= 0)
    rows = [stetje(d, P40) for d in range(35)]
    check(all(count > 0 and top < 0 for count, top in rows))
    print("P40", sum(r[0] for r in rows), max(r[1] for r in rows))


if __name__ == "__main__":
    run()
