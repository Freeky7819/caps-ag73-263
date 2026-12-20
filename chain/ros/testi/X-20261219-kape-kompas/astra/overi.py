"""Neodvisno od generatorja. Zagon: python -I -S -B overi.py 4"""
import sys
from pathlib import Path
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations

DIR=Path(__file__).resolve().parent
sys.path.insert(0,str(DIR))
from geometry import (V,ALL,E,M,rep,NEG,ADD,enc,image,symmetries,check)
from forms import certify
from pairs import scan,cases,setup,A,SUB

def witness():
    lines=(DIR/'kapa236.txt').read_text(encoding='ascii').splitlines()
    check(all(len(x)==7 and set(x)<=set('012') for x in lines))
    pts={tuple(map(int,x)) for x in lines}
    check(len(pts)==len(lines)==236)
    for x,y in combinations(pts,2):
        check(tuple((-a-b)%3 for a,b in zip(x,y)) not in pts)
    C,X,Y=({enc(p[:6]) for p in pts if p[-1]==i} for i in range(3))
    check(X==set(A) and C==set(E)|{NEG[i] for i in E} and len(Y)==112)
    check({NEG[x] for x in Y}==Y)
    m=[sum(y in Y for y in row) for row in SUB]
    check({z for z in ALL if m[z]==0}==C)
    cost=min(i for i in m if i)
    check(cost==11)
    z=next(z for z in ALL if m[z]==cost and
           not any(ADD[x][y]==z for x,y in combinations(C,2)))
    deleted={x for x in X if ADD[z][NEG[x]] in Y}
    check(len(deleted)==cost)
    check(all(ADD[x][y]!=z for x in X-deleted for y in Y))
    print("Preverjena kapa, a(7) >=",len(pts),flush=True)
    print("Po",cost,"izbrisih je mogoče v tretjem rezu vzeti",
          len(C)+1,"točk, dodamo",V[NEG[z]],flush=True)
    return frozenset(rep[x] for x in Y),len(C),cost-1

def part(ns):
    return scan(ns)

def verify(workers):
    B,cap,d=witness()
    from geometry import P,DOT
    # Število sekant skozi zunanjo točko in število majhnih rezov na točko.
    sums=Counter(NEG[ADD[x][y]] for x,y in combinations(A,2))
    check(min(sums[z] for z in ALL if z not in A)==10)
    check(Counter(tuple(sum(DOT[v][x]==i for x in A) for i in range(3)) for v in P)
          =={(22,45,45):56,(40,36,36):308})
    check(all(sum(DOT[v][x]==0 for v in M)==11 for x in A))
    check((cap,d)==(12,10))
    ns=[int(x) for x in (DIR/'oblike.txt').read_text(encoding='ascii').split()]
    mass=certify(ns)
    print("Predstavnice",len(ns),"pokritih form",mass,flush=True)
    cs=cases()
    frames=symmetries()[0]
    aligned=set()
    for f in frames:
        a=image(f)
        aligned.add(frozenset(rep[a[i]] for i in B))
    counts=Counter()
    survivors=[]
    with ProcessPoolExecutor(workers) as pool:
        for hist,exc in pool.map(part,(ns[j:j+128] for j in range(0,len(ns),128))):
            counts+=hist
            survivors.extend(exc)
    check(sum(counts.values())==len(ns)*len(cs))
    images=set()
    for n,j in survivors:
        a,_=setup(n)
        other=frozenset(a[i] for i in cs[j])
        check(other in aligned, "nepojasnjena izjema")
        images.add(other)
    check(images==aligned and len(images)==len(survivors)==42)
    print("Porazdelitev števila možnih vsot pred skupnim testom",sorted(counts.items()))
    print("Pregledanih parov",sum(counts.values()),"preživelih",len(survivors))
    print("Dve Hillovi kapi, skupaj do",d,"izbrisov: največ",cap,
          "manjkajočih vsot. Pri enakosti le znani par.")
    print("Za vsako tako razdelitev velja |K| <=",2*len(A)+cap,"- število izbrisov.")
    for threshold in (110,107,106):
        small=min(237-a-b for a in range(113) for b in range(a+1)
                  if b<threshold or a+b<224-d)
        print("Pri dopolnitvi od",threshold,"je za |K| >= 237 najmanjši rez vsaj",small)
        print("Pri 236 in rezu do",small-2,"je kapa afino enakovredna znani.")

if __name__=="__main__":
    verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
