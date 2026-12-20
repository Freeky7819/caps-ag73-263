"""Stik med cenami Astre in geometrijskimi pregledi. Glej MOST64.md."""

from collections import Counter, defaultdict
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent
ASTRA = ROOT.parent / "X-20261219-kape-kompas" / "astra"
KINDS = ("PP", "PQ", "QQ")
SIZES = {16: 748, 17: 143, 18: 20, 19: 1}


def require(ok, where):
    if not ok:
        raise ValueError(where)


def paths(amount):
    yield 0, 16, "stik16"
    for a in range(17, 20):
        yield 0, a, "stik40"
        yield 0, a, "dodatne40"
        yield 1, a, "vecPQ"
        yield 2, a, "qq40"
    if amount == 76:
        yield 2, 18, "vecQQ"
    yield 0, 17, "vecPP"
    yield 0, 17, "vecPP_rob"
    yield 0, 18, "vecPP"


def verify(certificate, partial=False, amount=64):
    data, _ = json.loads(certificate)
    wanted = set(map(tuple, data))
    require(
        len(data) == len(wanted) == amount and amount in (64, 76),
        "število različnih stikov",
    )
    require(
        all(len(t) == 5 and t[0] in range(3) and t[1] in SIZES for t in wanted),
        "vrsta ali velikost",
    )
    bank = defaultdict(set)
    seen = defaultdict(set)
    totals = defaultdict(Counter)
    shape = {}
    for kind, a, stem in paths(amount):
        f = ROOT / "rezultati" / f"{stem}_{a}.txt"
        if partial and not f.exists():
            print("Manjka", f.name)
            continue
        for line in f.read_text("ascii").splitlines():
            x, *numbers = line.split()
            model = bytes.fromhex(x)
            require(len(set(model)) == len(model) == a and max(model) < 81, line)
            g, b0, b, c, d, left, right, passed, nodes, *extra, opened = map(
                int, numbers
            )
            require(
                b0 == a
                and g >= 1
                and left >= 0
                and right >= 0
                and 0 <= passed <= min(left * right, nodes),
                line,
            )
            require(
                len(extra) == int(a == 16 or a == 17 and stem.startswith("vecPP"))
                and 0 <= sum(extra) <= passed
                and opened == 0,
                line,
            )
            require(shape.setdefault(model, g) == g, line)
            bank[a].add(model)
            key = kind, a, b, c, d
            # Dodatni arhiv QQ ponovi tudi en že pokrit primer.
            if stem == "vecQQ" and key == (2, 18, 17, 17, 10):
                require(model in seen[key], line)
                continue
            if key not in wanted:
                continue
            require(model not in seen[key], line)
            seen[key].add(model)
            totals[kind, a].update(
                blokov=1,
                parov=left * right,
                po_filtru=passed,
                vozlišč=nodes,
                prič=sum(extra),
            )
    whole = 0
    for key in sorted(wanted):
        kind, a, *_ = key
        if len(bank[a]) != SIZES[a] or seen[key] != bank[a]:
            if partial:
                print("Nepopolno", key, len(seen[key]), "/", SIZES[a])
                continue
            raise ValueError((key, len(seen[key]), len(bank[a]), SIZES[a]))
        totals[kind, a]["mrež"] += 1
        whole += 1
    total = Counter()
    for (kind, a), row in sorted(totals.items()):
        print(KINDS[kind], a, dict(row))
        total.update(row)
    print("Skupaj", dict(total))
    if not partial:
        require(whole == amount, "pokritje")
        print(
            f"Arhivi pokrivajo vseh {amount} zahtevanih mrež. Nujnost seznama in ponovitev geometrije sta ločena koraka."
        )


if __name__ == "__main__":
    args = sys.argv[1:]
    partial = args[:1] == ["--stanje"]
    if partial:
        args = args[1:]
    amount = 76 if args[:1] == ["--76"] else 64
    if amount == 76:
        args = args[1:]
    require(len(args) <= 1, "most64.py [--stanje] [--76] [pot do potrdila]")
    p = (
        Path(args[0])
        if args
        else ASTRA / ("manj102.json" if amount == 64 else "brez17.json")
    )
    verify(p.read_text("ascii"), partial, amount)
