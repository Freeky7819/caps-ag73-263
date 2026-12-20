"""Dodatek k KROG264 s 34 dvojnimi vlakni."""

from pathlib import Path
import sys
import json

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from krog264 import T, F, check, cena, mreze, variance


def run():
    data = json.loads((ROOT / "rezultati/precne264.json").read_text("ascii"))
    check([(ids, h) for ids, h, _ in data] == [
        ([1, 2, 5, 6], 1), ([0, 1, 2], 34), (list(range(8)), 64)])
    check([F[i] for i in [1, 2, 5, 6]] == [
        (102, 101, 61), (102, 100, 62), (101, 100, 63), (101, 99, 64)])
    prices = []
    for ids, h, w in data:
        check(len(w) == 38 and all(type(v) is int for v in w) and min(w[6:]) >= 0)
        prices.append(({F[j] for j in ids}, h, [(i, v) for i, v in enumerate(w) if v]))
    low = [None]*3
    total = 0
    for hist, views in mreze():
        n = len(views)
        total += 1
        vsota = 364*(sum(r[1]-r[2] for r in views[0]) % 3 == 0)
        g = 60*204+364*sum(264*K[2][2]-60**2 for K in views[1:])
        vec = cena(views[0], vsota, g, 34)
        for K in views[1:]:
            w = cena(K, vsota, variance(K), 34)
            vec = [u+v for u, v in zip(vec, w, strict=True)]
        for i, (group, h, weights) in enumerate(prices):
            count = sum(p in group for p in hist)
            gap = n*10**10*(364*count-h)-sum(w*vec[j] for j, w in weights)
            check(gap > 0, (i, views, gap))
            if low[i] is None or gap < low[i]:
                low[i] = gap
    check(total == 1059713)
    print(total, low)


if __name__ == "__main__":
    run()
