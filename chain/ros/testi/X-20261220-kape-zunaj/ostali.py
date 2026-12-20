"""Stik 41 in 41+ pod desetimi točkami."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mesani import join, middle, encode
from ena42 import DELTA, deletions, few, faces, full, row, flat_affine
from stik102 import (
    check,
    bank41,
    ROOT,
    solve,
    parallel_axes,
    ThreadPoolExecutor,
    ProcessPoolExecutor,
)
from face import orbit, tables
from collections import Counter


def flats(bank):
    found = []
    nums = Counter()
    for X in bank:
        for F in faces(X):
            for i, T in enumerate(F):
                if len(T) > 9 or full(T):
                    continue
                y, z = (F[k] for k in range(3) if k != i)
                nums[len(T), len(y), len(z)] += 1
                if len(T) == 1:
                    check(len(y) == len(z) == 20)
                    continue
                check(len(T) in (5, 6))
                found.append((row(T), row(y), row(z)))
    print(nums, flush=True)
    return found


def one():
    s = next(iter(orbit()))
    counts = Counter()
    for x in tables():
        u = (1 << 81) - 1
        for p in s:
            u &= ~x[p]
        counts[u.bit_count()] += 1
    check(max(counts) <= 1)
    print(counts, flush=True)


def flatjobs(bank):
    master = flats(bank)
    check(len(master) == 30)
    more = flats([tuple(DELTA), *deletions(3), *few(0), *few(1), *few(2)])
    check(len(more) == 7 and all(len(x) + len(y) + len(z) == 42 for x, y, z in more))
    for j, (x, l, r) in enumerate(master):
        for k, Y in [(4141, master), (4142, more)]:
            right = set()
            for u, y, z in Y:
                if len(u) != len(x):
                    continue
                for g in flat_affine(u, x):
                    right.add(
                        (bytes(sorted(g[i] for i in y)), bytes(sorted(g[i] for i in z)))
                    )
            if not right:
                continue
            L = len(right)
            head = f"{j} {k} 1 {L}\n" + encode(x) + encode(l) + encode(r)
            tail = "".join(encode(y) + encode(z) for y, z in sorted(right))
            yield j, k, len(x), 0, 1, L, head.encode("ascii"), tail.encode("ascii")


def small(M):
    for i, (x, b) in enumerate(M):
        for n in sorted(b):
            if n == 41:
                continue
            L, R = b[n][0], b[41][1]
            k = 100 * n + 41
            if len(L) * len(R) > len(b[41][0]) * len(b[n][1]):
                L, R = b[41][0], b[n][1]
                k = 4100 + n
            start = encode(x) + "".join(encode(y) + encode(z) for y, z in L)
            step = max(1, 6000000 // len(L))
            for lo in range(0, len(R), step):
                batch = R[lo : lo + step]
                head = f"{i} {k} {len(L)} {len(batch)}\n" + start
                tail = "".join(encode(y) + encode(z) for y, z in batch)
                yield i, k, len(x), lo, len(L), len(batch), head.encode(
                    "ascii"
                ), tail.encode("ascii")


def dispatch(q):
    exe, job = q
    return solve((exe, job), "102" if job[1] == 4141 else "101")


def run():
    if len(sys.argv) not in (2, 3):
        raise SystemExit("ostali.py EXE [1..16]")
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    check(1 <= n <= 16)
    exe = str(Path(sys.argv[1]).resolve(strict=True))
    one()
    bank = bank41()
    C = [(x, b) for x, b in join(middle(bank, True), True) if len(b) > 1]
    print("Celic", len(C), flush=True)
    with ProcessPoolExecutor(n) as pool:
        rec = list(pool.map(parallel_axes, enumerate(C)))
    for name, J in (("kratki", small(rec)), ("ravni", flatjobs(bank))):
        with ThreadPoolExecutor(n) as pool:
            result = list(pool.map(dispatch, ((exe, q) for q in J)))
        ref = [
            list(map(int, t.split()))
            for t in (ROOT / "rezultati" / (name + ".txt"))
            .read_text("ascii")
            .splitlines()
        ]
        check(sorted(result) == ref)
        print(
            name,
            len(result),
            *(sum(q[i] for q in result) for i in range(6, 11)),
            flush=True,
        )
    print("PASS")


if __name__ == "__main__":
    run()
