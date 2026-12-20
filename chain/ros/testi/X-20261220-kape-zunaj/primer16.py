"""Pri PP s stikom 16 je pogoj oddaljenosti lahko bistven."""

from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import modeli
from stars import P, S, N, check
from face import vec, dot


def cap(K, n):
    check(
        len(K) == n
        and all(
            tuple((-x - y) % 3 for x, y in zip(a, b)) not in K
            for a, b in combinations(K, 2)
        )
    )


def example():
    B = {(i, *vec(x)) for i, row in enumerate((P, [N[x] for x in P], S)) for x in row}
    cap(B, 112)
    grid = ((18, 18, 9), (18, 18, 9), (9, 9, 4))
    goal = ((16, 15, 9), (15, 16, 9), (9, 9, 4))
    for u in product(range(3), repeat=6):
        if not any(u[1:]):
            continue
        cells = [
            [sorted(x for x in B if x[0] == i and dot(x, u) == j) for j in range(3)]
            for i in range(3)
        ]
        if tuple(tuple(map(len, L)) for L in cells) != grid:
            continue
        K = {
            x
            for R, L in zip(goal, cells, strict=True)
            for k, M in zip(R, L, strict=True)
            for x in M[:k]
        }
        cap(K, 102)
        check(K <= B)
        print("Druga normala", u, "mreža", goal, "skupnih z B", len(K & B))
        heights = []
        for v in product(range(3), repeat=6):
            if v >= tuple(-q % 3 for q in v):
                continue
            heights.extend([sum(dot(x, v) == j for x in K) for j in range(3)])
        check(len(heights) == 1092)
        print(
            "Največji sloj", max(heights), "slojev 41+", sum(n >= 41 for n in heights)
        )
        return
    raise ValueError("Ni pričakovane mreže")


if __name__ == "__main__":
    example()
