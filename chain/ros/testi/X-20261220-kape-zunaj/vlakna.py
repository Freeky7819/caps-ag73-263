"""Točke, ki jih lahko dodamo po izbrisih iz modela za 41, glej VLAKNA.md."""
import sys
from pathlib import Path
from itertools import combinations, product
from collections import Counter
from math import comb

sys.path.insert(0,str(Path(__file__).resolve().parent))
from stik102 import bank41, check

def third(x,y):
    return sum(h*((-((x//h)%3)-((y//h)%3))%3) for h in (1,3,9,27,81))

def deletions(X,table,k):
    S = set(range(243))-set(X)
    pairs = {z:[] for z in S}
    for i,j in combinations(range(len(X)),2):
        pairs[table[X[i]][X[j]]].append((i,j))
    sets = Counter()
    for edges in pairs.values():
        if len(edges)>k:
            continue
        check(len({i for e in edges for i in e})==2*len(edges))
        # Vsak ključ se za to zunanjo točko upošteva največ enkrat.
        hit = set()
        for choice in product(*edges):
            for rest in combinations(set(range(41))-set(choice),k-len(choice)):
                hit.add(tuple(sorted(choice+rest)))
        sets.update(hit)
    hist = Counter(k+count for count in sets.values())
    hist[k] += comb(41,k)-len(sets)
    return +hist

def run():
    T = [[third(i,j) for i in range(243)] for j in range(243)]
    bank = bank41()
    check(len(bank)==278)
    for k in (1,2,3):
        data = Counter()
        for X in bank:
            data.update(deletions(X,T,k))
        check(sum(data.values())==278*comb(41,k))
        print(k,sum(data.values()),max(data),sorted(data.items()),flush=True)
        check(max(data)<=20)

if __name__=='__main__':
    run()
