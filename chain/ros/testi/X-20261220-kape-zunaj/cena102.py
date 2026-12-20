"""Cene pri 102 točkah. Brez predpostavke P103."""

from pathlib import Path
import sys, json

ROOT = Path(__file__).resolve().parent
sys.path[:0] = [
    str(ROOT),
    str(ROOT.parent / "X-20261219-kape-kompas" / "astra"),
    str(ROOT.parent / "X-20261219-kape-pogledi"),
]
from views import m, layouts, make, others, sorted3, rows_allowed, panel
from prag43 import fixed


def rows(t, mode, lim):
    allowed = set(m.profiles(102, 45))
    for X in layouts(t, mode, allowed):
        if any(
            sorted3(q) not in rows_allowed(t[i], mode if i == 0 else "")
            for i, q in enumerate(X)
            if t[i] in (41, 42)
        ):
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
        yield X, E, L


def groups(t, mode):
    for i, n in enumerate(t):
        if n in (41, 42):
            H = panel(n, mode if i == 0 else "", -1)
            yield i, H, sorted(set().union(*H))


def cases():
    for b in range(45, 40, -1):
        for a in range(45, max(b, 42) - 1, -1):
            for mode in m.fullmode(a):
                yield (a, b, 102 - a - b), mode


def dot(a, b):
    return sum(i * j for i, j in zip(a, b, strict=True))


def verify(cases, rows, filename):
    data = json.loads((ROOT / "rezultati" / filename).read_text("ascii"))
    for (t, mode), (u, kind, lim, length, w) in zip(cases(), data, strict=True):
        m.check(t == tuple(u) and mode == kind and lim in (15, 16))
        m.check(all(type(k) is int for k in w))
        first = True
        count = 0
        peak = None
        for X, E, L in rows(t, mode, lim):
            if first:
                ne, nl = len(E), len(L)
                m.check(all(k >= 0 for k in w[ne : ne + nl]))
                first = False
                tables = []
                left = w[ne + nl :]
                for i, H, labels in groups(t, mode):
                    h = len(labels)
                    f = dict(zip(labels, left[:h], strict=True))
                    m.check(all(sum(f[q] * n for q, n in c.items()) >= 0 for c in H))
                    tables.append((i, f))
                    left = left[h:]
                m.check(not left)
            m.check(len(E) == ne and len(L) == nl)
            score = dot(E + L, w[: ne + nl]) + sum(f[sorted3(X[i])] for i, f in tables)
            m.check(score < 0)
            peak = score if peak is None else max(peak, score)
            count += 1
        m.check(count == length and count > 0)
        print(t, mode, lim, count, peak, flush=True)


def run():
    verify(cases, rows, "cena102.json")
    print("V oddaljeni 102 ob a>=42 sledi b<=40, ob vhodih v STO_DVE.md.")


if __name__ == "__main__":
    run()
