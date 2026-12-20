"""Nevzporedni 42+ v oddaljeni 100- ali 98-kapi. V obeh delih preveri vsako vrstico."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stik102 import (
    ROOT,
    check,
    solve,
    parallel_axes,
    cells102,
    jobs,
    ThreadPoolExecutor,
    ProcessPoolExecutor,
)
from ena42 import build, flatentries
from functools import partial


def run(target="100"):
    check(target in ("98", "100"))
    if len(sys.argv) not in (2, 3):
        raise SystemExit("smeri100.py EXE [1..16]")
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    check(1 <= n <= 16)
    exe = str(Path(sys.argv[1]).resolve(strict=True))
    for lim in [15, 1]:
        C = cells102([], 15) if lim == 15 else build(True)
        with ProcessPoolExecutor(n) as pool:
            rec = list(pool.map(parallel_axes, enumerate(C)))
        if lim == 1:
            rec.extend(flatentries())
        tasks = list(jobs(rec))
        ref = [
            list(map(int, t.split()))
            for t in (ROOT / "rezultati" / f"smeri{target}_{lim}.txt")
            .read_text("ascii")
            .splitlines()
        ]
        check(sorted([list(q[:6]) for q in tasks]) == [r[:6] for r in ref])
        print("Sklop", lim, len(ref), flush=True)
        with ThreadPoolExecutor(n) as pool:
            result = list(
                pool.map(partial(solve, target=target), ((exe, q) for q in tasks))
            )
        check(sorted(result) == ref)
        print(
            len(result), *(sum(q[i] for q in result) for i in range(6, 11)), flush=True
        )
    print("PASS")


if __name__ == "__main__":
    run()
