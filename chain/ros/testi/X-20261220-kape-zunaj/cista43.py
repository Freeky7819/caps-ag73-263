"""Izključitev sloja nad 42 z omejitvijo na stike s 40."""

import sys
import json
from pathlib import Path
from itertools import product

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from veliki102 import row, fixed, m, dot, check, geometry, centered44, partition, forms
from views import others
from dopolni import layouts


def cases():
    for a in (43, 44, 45):
        for b in range((103 - a) // 2, 41):
            yield (a, b, 102 - a - b)


def rows(t):
    cs = [v for v in product(range(3), repeat=3) if dot(v, t) == 1]
    for X in layouts(t, "full", set(m.profiles(102, 40))):
        if t[0] == 43 and any(
            w[0] == 18 and sum(w) == 40 for Z in others(X) for w in Z
        ):
            continue
        e, l = row(t, X, cs, False)
        if t[0] == 44:
            l.extend(fixed(t, X)[-1])
        d = fixed(t, X)[0] if t[0] == 44 else 0
        yield X, e, l, d


def run():
    data = json.loads((ROOT / "rezultati" / "cista43.json").read_text("ascii"))
    geometry()
    check(max(i + 2 * j for i, j in forms(5)) == 162)
    total = 0
    peaks = []
    for t in cases():
        a, b, c = t
        M = list(rows(t))
        for mode in ([0, 1] if a == 44 and b in (29, 35) else [-1]):
            u, k, w = data.pop(0)
            check(tuple(u) == t and k == mode and all(type(s) is int for s in w))
            stream = centered44(t, M) if k == 0 else partition(t, M, k)
            prices = []
            for _, e, l in stream:
                check(min(w[len(e) :]) >= 0)
                prices.append(sum(x * y for x, y in zip(e + l, w, strict=True)))
            check(prices and max(prices) < 0)
            peaks.append(max(prices))
            total += len(prices)
            print(t, k, len(prices), max(prices), flush=True)
    check(not data)
    print("OK", len(peaks), total, max(peaks))


if __name__ == "__main__":
    run()
