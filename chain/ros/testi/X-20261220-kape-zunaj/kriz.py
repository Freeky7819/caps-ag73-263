"""Skupna celica dveh hiperravnin in osi do dveh neodvisnih strigov."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from modeli import bank41
from stici42 import (
    types,
    cut,
    affine,
    canonical,
    row,
    faces,
    sig,
    check,
    combinations,
    defaultdict,
)


def banks(M):
    bank = list(types())
    groups = []
    lookup = defaultdict(list)
    for s in (18, 17, 16):
        for x, L, G in cut(bank, s):
            lookup[sig(x)].append(len(groups))
            groups.append((x, L, G, set()))
    seen = 0
    for X in M:
        for F in faces(X):
            for i, T in enumerate(F):
                U, V = (F[j] for j in range(3) if j != i)
                if len(T) < 16 or max(len(U), len(V)) > 16:
                    continue
                for index in lookup[sig(T)]:
                    x, L, G, choices = groups[index]
                    f = next(affine(T, x), None)
                    if f is None:
                        continue
                    choices.add(canonical([f[v] for v in U], [f[v] for v in V]))
                    seen += 1
                    break
    print("Skupne celice", len(groups), "združljive pojavitve", seen, flush=True)
    return groups


def left(x, L, G, d):
    seq = []
    seen = set()
    for i, (y, z) in enumerate(L):
        rem = len(x) + len(y) + len(z) - (45 - d)
        for k in range(rem + 1):
            for aa in combinations(y, k):
                a = row(set(y) - set(aa))
                for bb in combinations(z, rem - k):
                    b = row(set(z) - set(bb))
                    key = canonical(a, b)
                    if key in seen:
                        continue
                    seen.update(
                        canonical([g[t] for t in a], [g[t] for t in b]) for g in G
                    )
                    seq.append((i, a, b))
    return seq


def right(choices, G):
    return sorted(
        {canonical([g[t] for t in u], [g[t] for t in v]) for u, v in choices for g in G}
    )


def encode(T):
    return str(len(T)) + " " + " ".join(str(x) for x in T) + "\n"


def probe(job):
    import subprocess

    j, entry, exe = job
    x, L, G, R = entry
    S = right(R, G)
    data = "".join(encode(u) + encode(v) for u, v in S)
    results = []
    for d in (0, 2):
        T = left(x, L, G, d)
        if not T or not S:
            continue
        lh = "".join(encode(y) + encode(z) for i, y, z in T)
        inp = f"{j} {d} {len(T)} {len(S)}\n" + encode(x) + lh + data
        out = subprocess.run(
            [exe], input=inp.encode("ascii"), stdout=subprocess.PIPE, check=True
        )
        a = list(map(int, out.stdout.split()))
        check(len(a) == 9 and a[:5] == [j, d, len(T), len(S), len(T) * len(S)])
        check(a[4] >= a[5] >= a[7] >= 0 and a[6] >= a[5] and a[8] == 0)
        results.append(a)
        print(*a, flush=True)
    return results


def run():
    from concurrent.futures import ProcessPoolExecutor

    if len(sys.argv) not in (2, 3):
        raise SystemExit("kriz.py EXE [1..16]")
    exe = str(Path(sys.argv[1]).resolve(strict=True))
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    check(1 <= workers <= 16)
    M = bank41()
    check(
        M
        == [
            bytes.fromhex(z)
            for z in (ROOT / "rezultati" / "modeli.txt").read_text("ascii").splitlines()
        ]
    )
    groups = banks(M)
    jobs = [(j, g, exe) for j, g in enumerate(groups)]
    with ProcessPoolExecutor(workers) as pool:
        out = [s for part in pool.map(probe, jobs) for s in part]
    path = ROOT / "rezultati" / "kriz.txt"
    check(
        out == [list(map(int, l.split())) for l in path.read_text("ascii").splitlines()]
    )
    for d in (0, 2):
        print(
            "Pri",
            45 - d,
            "skupaj",
            *(sum(s[j] for s in out if s[1] == d) for j in range(4, 9)),
        )
    print("PASS")


if __name__ == "__main__":
    run()
