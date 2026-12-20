"""Dva nevzporedna sloja z 41 točkami pri oddaljeni 101-kapi."""

import sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from functools import partial

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from oba41 import alljobs
from ostali import flatjobs, one
from stik import classify, blocks, task, right
from stik102 import check, bank41, encode, affine, solve


def shortjobs(j, pairs):
    x, _, _, L, R = pairs
    if not L or not R:
        return
    step = max(1, 100000 // len(R))
    cut = 1200 if j == 8 else 0
    if cut:
        check(len(x) == 18 and step == 2 and len(L) >= cut)
    # Začetek je že preverjen brez menjave obeh osi.
    if len(x) > 18 or len(L) <= step:
        cut = len(L)
    if cut:
        for i, k, lo, size, l, r, p, q in blocks((j, pairs), [4141]):
            if lo >= cut:
                break
            yield i, k, size, lo, l, r, p, q
        if cut == len(L):
            return
    G = list(affine(x, x))
    seen = set()
    groups = []
    sizes = []
    for y, z in L:
        orbit = right([(y, z)], G)
        check((y, z) in orbit and not seen.intersection(orbit))
        seen.update(orbit)
        groups.append("".join(encode(u) + encode(v) for u, v in orbit).encode("ascii"))
        sizes.append(len(orbit))
    check(seen == set(R) and sum(sizes) == len(R) == len(seen))
    for lo in range(cut, len(L), step):
        # Manjši indeks orbite postavimo na levo.
        batch = L[lo : lo + step]
        n = sum(sizes[lo:])
        head = f"{j} 4141 {len(batch)} {n}\n" + encode(x)
        head += "".join(encode(y) + encode(z) for y, z in batch)
        yield j, 4141, len(x), lo, len(batch), n, head.encode("ascii"), b"".join(groups[lo:])


def jobs(mode, workers):
    if mode == "16":
        cells = classify(bank41(), False)
        with ProcessPoolExecutor(workers) as pool:
            for j, pairs in enumerate(pool.map(task, enumerate(cells))):
                yield from shortjobs(j, pairs)
    elif mode == "r":
        one()
        for job in flatjobs(bank41()):
            if job[1] == 4141:
                yield job
    else:
        yield from alljobs(mode, workers)


def run():
    if len(sys.argv) not in (3, 4):
        raise SystemExit("ozki101.py EXE|--glave 16|15|10|5|r [1..16]")
    mode = sys.argv[2]
    workers = int(sys.argv[3]) if len(sys.argv) == 4 else 1
    check(mode in ("16", "15", "10", "5", "r") and 1 <= workers <= 16)
    ref = [
        list(map(int, t.split()))
        for t in (ROOT / "rezultati" / ("ozki101_" + mode + ".txt"))
        .read_text("ascii")
        .splitlines()
    ]
    for row in ref:
        check(len(row) == 11 and row[10] == 0 and row[6] == row[4] * row[5])
        check(row[6] >= row[7] >= row[9] >= 0 and row[8] >= row[7])
    items = jobs(mode, workers)
    if sys.argv[1] == "--glave":
        check(sorted(list(job[:6]) for job in items) == [r[:6] for r in ref])
        print("Ujemanje glav, brez ponovitve iskanja")
    else:
        exe = str(Path(sys.argv[1]).resolve(strict=True))
        with ThreadPoolExecutor(workers) as pool:
            result = []
            for i, r in enumerate(pool.map(partial(solve, target="101"), ((exe, q) for q in items))):
                result.append(r)
                if i % 50 == 0:
                    print(i, len(ref), flush=True)
        check(sorted(result) == ref)
        print("PASS")
    print(mode, len(ref), *(sum(q[i] for q in ref) for i in range(6, 11)))


if __name__ == "__main__":
    run()
