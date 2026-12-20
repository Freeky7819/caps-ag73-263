"""Prečne 41-kape ob enem velikem sloju. Vhodi iz DVE in #263."""

import sys
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "X-20261219-kape-kompas" / "astra"))
from sam104 import base, verify, check, m, geometry


def targets():
    for a, B in ((45, [29, 30, 31, 32, 33, 34, 36]), (43, range(30, 40))):
        for b in B:
            yield (a, b, 103 - a - b)


def rows(t, lower=0):
    for (x, y, z), E, L in base(t, True):
        if max(y + z) > 16:
            continue
        n = sum(
            x[i] >= lower and x[i] + y[j] + z[(-i - j) % 3] == 41
            for i in range(3)
            for j in range(3)
        )
        yield E, L, n


def run():
    m.regime(False)
    geometry()
    for lower, keyfile in [(0, "cena"), (16, "skupaj")]:
        section(lower, keyfile)


def section(lower, keyfile):
    data = json.loads((ROOT / "rezultati" / (keyfile + ".json")).read_text("ascii"))
    for t, (key, bound, w) in zip(targets(), data, strict=True):
        check(
            tuple(key) == t
            and type(bound) is int
            and bound >= (35 if lower == 0 else 25)
        )
        verify(
            (t, bound),
            ((E, L + [bound - 1 - 121 * n]) for E, L, n in rows(t, lower)),
            w,
        )
    print(
        "Pri skupni celici z vsaj",
        lower,
        "točkami je prečnih 41-slojev vsaj",
        min(s[1] for s in data),
    )


if __name__ == "__main__":
    run()
