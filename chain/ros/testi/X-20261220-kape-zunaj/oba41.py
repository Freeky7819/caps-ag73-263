"""Dve 41-kapi v oddaljeni 102. Načini 16 (vsaj 16), 15 (točno 15) 10 (10 do 14) in 5 (5 do 9 polnega razpetja)."""

import sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from stik import classify, blocks, task
from stik102 import (
    bank41,
    parallel_axes,
    encode,
    check,
    solve,
    sig,
    affine,
    faces,
    row,
    canonical,
    defaultdict,
)


from ena42 import full


def middle(bank, tiny=False):
    C = []
    idx = defaultdict(list)
    for j, X in enumerate(bank):
        for F in faces(X):
            for i, T in enumerate(F):
                if tiny:
                    if not (5 <= len(T) <= 9 and full(T)):
                        continue
                elif not (10 <= len(T) <= 14):
                    continue
                y, z = (F[k] for k in range(3) if k != i)
                q = sig(T)
                for k in idx[q]:
                    x, b = C[k]
                    g = next(affine(T, x), None)
                    if g is not None:
                        break
                else:
                    x = row(T)
                    b = defaultdict(set)
                    idx[q].append(len(C))
                    C.append((x, b))
                    g = bytes(range(81))
                b[41].add(canonical([g[t] for t in y], [g[t] for t in z]))

    return C


def lowjobs(T):
    for i, (x, b) in enumerate(T):
        L, R = b[41]
        suffix = "".join(encode(y) + encode(z) for y, z in R).encode("ascii")
        step = max(1, 900000 // len(R))
        for lo in range(0, len(L), step):
            batch = L[lo : lo + step]
            head = (
                f"{i} 4141 {len(batch)} {len(R)}\n"
                + encode(x)
                + "".join(encode(y) + encode(z) for y, z in batch)
            )
            yield i, 4141, len(x), lo, len(batch), len(R), head.encode("ascii"), suffix


def tinyjobs(T):
    for i, (x, b) in enumerate(T):
        L, R = b[41]
        suffix = "".join(encode(y) + encode(z) for y, z in L).encode("ascii")
        step = max(1, 18000000 // len(L))
        for lo in range(0, len(R), step):
            batch = R[lo : lo + step]
            head = f"{i} 4141 {len(L)} {len(batch)}\n" + encode(x)
            tail = "".join(encode(y) + encode(z) for y, z in batch).encode("ascii")
            yield i, 4141, len(x), lo, len(L), len(batch), head.encode(
                "ascii"
            ) + suffix, tail


def alljobs(mode, workers):
    bank = bank41()
    if mode in ("10", "5"):
        cells = middle(bank, mode == "5")
        with ProcessPoolExecutor(workers) as pool:
            out = list(pool.map(parallel_axes, enumerate(cells)))
        yield from (tinyjobs if mode == "5" else lowjobs)(out)
    else:
        cells = classify(bank, mode == "15")
        with ProcessPoolExecutor(workers) as pool:
            out = list(pool.map(task, enumerate(cells)))
        for t in enumerate(out):
            for j, k, lo, size, l, r, p, q in blocks(t, [4141]):
                yield j, k, size, lo, l, r, p, q


def run():
    if len(sys.argv) not in (3, 4):
        raise SystemExit("oba41.py EXE 16|15|10|5 [1..16]")
    exe = str(Path(sys.argv[1]).resolve(strict=True))
    mode = sys.argv[2]
    workers = int(sys.argv[3]) if len(sys.argv) == 4 else 1
    check(mode in ("16", "15", "10", "5") and 1 <= workers <= 16)
    ref = [
        list(map(int, t.split()))
        for t in (ROOT / "rezultati" / ("oba41_" + mode + ".txt"))
        .read_text("ascii")
        .splitlines()
    ]
    jobs = alljobs(mode, workers)
    with ThreadPoolExecutor(workers) as pool:
        result = []
        for i, r in enumerate(pool.map(solve, ((exe, q) for q in jobs))):
            result.append(r)
            if i % 50 == 0:
                print(i, len(ref), flush=True)
    check(sorted(result) == ref)
    for n in sorted(set(r[2] for r in result)):
        print(n, *(sum(r[i] for r in result if r[2] == n) for i in range(6, 11)))
    print("PASS")


if __name__ == "__main__":
    run()
