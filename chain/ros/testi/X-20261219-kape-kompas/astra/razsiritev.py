"""Dodatni pregled relativnih leg za 11 do 14 izbrisov."""
import sys
from pathlib import Path
from math import comb
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
from collections import Counter

DIR=Path(__file__).resolve().parent
sys.path.insert(0,str(DIR))
from pairs import scan,cases,A
from geometry import check,ADD,ALL
from forms import certify

def part(ns):
    return scan(ns,14,16,11)

def triple():
    shifts=[{ADD[i][x] for x in A} for i in ALL]
    dist=Counter(len(shifts[0]&shifts[x]&shifts[y]) for x,y in combinations(range(1,729),2))
    print("Preseki treh premikov",sorted(dist.items()),flush=True)
    return max(dist)

def expensive(e,a,h):
    b=e-a
    if e<12:return 0
    bounds=[]
    for p in range(1,101):
        q=100-p
        cost=min(p*comb(r,3)+q*comb(12-r,3) for r in range(12-b,min(a,12)+1))
        if cost:
            bounds.append(h*(p*comb(a,3)+q*comb(b,3))//cost)
    return min(bounds)

def verify(workers):
    ns=list(map(int,(DIR/'oblike.txt').read_text('ascii').split()))
    h=triple()
    mass=certify(ns)
    print("Pokritih form",mass,flush=True)
    n=0
    with ProcessPoolExecutor(workers) as pool:
        for i,(dist,bad) in enumerate(pool.map(part,(ns[j:j+32] for j in range(0,len(ns),32)))):
            check(not bad,"odprta veja pri pragu 11")
            n+=sum(dist.values())
            if i%200==199:print("Pregledanih",n,flush=True)
    check(n==len(ns)*len(cases()))
    print("Vseh parov",n,"pri pragu 11 in e <= 14 manjka največ 15 cenejših vsot.")
    for e in range(11,15):
        v=max(expensive(e,a,h) for a in range((e+1)//2,e+1))
        print("Izbrisi",e,"dražjih največ",v,"skupaj največ",15+v,
              "velikost kape največ",224-e+15+v)
        check(224-e+15+v<236)

if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
