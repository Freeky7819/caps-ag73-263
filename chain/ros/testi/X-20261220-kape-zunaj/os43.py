"""Vse lege 43 proti 40 s skupno celico 18."""

import sys
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from stik102 import few, faces, affine, canonical, axes, check, defaultdict, encode
from stik40 import models
from collections import Counter


def faces43():
    bank = models(18)
    out = defaultdict(set)
    for x in few(2):
        for F in faces(x):
            for i, p in enumerate(F):
                if len(p) < 18:
                    continue
                y, z = [F[j] for j in range(3) if j != i]
                for a, s in enumerate(bank):
                    g = next(affine(p, s), None)
                    if g is not None:
                        out[a].add(canonical([g[t] for t in y], [g[t] for t in z]))
                        break
                else:
                    raise ValueError(p)
    for i, b in out.items():
        u = bank[i]
        G = list(affine(u, u))
        L, R = axes(b, G)
        print(
            "bank",
            i,
            u.hex(),
            len(b),
            len(G),
            len(L),
            len(R),
            Counter(len(t[0]) for t in L),
            flush=True,
        )
        yield i, u, G, L


def generate(i, u, G, L):
    data = encode(u) + str(len(G)) + "\n"
    for g in G:
        data += " ".join(map(str, g)) + "\n"
    data += str(len(L)) + "\n"
    for y, z in L:
        data += encode(y) + encode(z)
    return data


from concurrent.futures import ThreadPoolExecutor, as_completed


def block(exe, i, data, lo, hi):
    q = subprocess.run(
        [exe],
        input=(data + f"{lo} {hi}\n").encode("ascii"),
        stdout=subprocess.PIPE,
        check=True,
    )
    stats = []
    for j, line in zip(range(lo, hi), q.stdout.splitlines(), strict=True):
        k, total, passed, nodes, near, opened = map(int, line.split())
        check(
            k == j and total >= passed >= near >= 0 and nodes >= passed and not opened
        )
        stats.append([i, k, total, passed, nodes, near, opened])
    return stats


def run():
    exe = str(Path(sys.argv[1]).resolve(strict=True))
    tasks = []
    for i, u, G, L in faces43():
        data = generate(i, u, G, L)
        for k in range(0, len(L), 7):
            tasks.append((exe, i, data, k, min(len(L), k + 7)))
    out = []
    with ThreadPoolExecutor(int(sys.argv[2])) as pool:
        jobs = [pool.submit(block, *t) for t in tasks]
        for j, f in enumerate(as_completed(jobs), 1):
            out.extend(f.result())
            print(j, len(tasks), len(out), flush=True)
    out.sort()
    check(len(out) == 69)
    dest = ROOT / "rezultati" / "os43.txt"
    s = "".join(" ".join(map(str, row)) + "\n" for row in out)
    if sys.argv[3:] == ["--zapisi"]:
        dest.write_text(s, encoding="ascii")
    else:
        check(not sys.argv[3:] and s == dest.read_text("ascii"))
    for i in sorted({row[0] for row in out}):
        rows = [r for r in out if r[0] == i]
        print(i, len(rows), *[sum(r[j] for r in rows) for j in range(2, 7)])
    print("OK")


if __name__ == "__main__":
    run()
