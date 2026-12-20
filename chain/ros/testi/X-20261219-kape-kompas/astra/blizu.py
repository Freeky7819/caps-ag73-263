"""Klasifikacija 102- in 103-kap blizu 112-kape v F3^6."""
import sys
from pathlib import Path
from itertools import combinations,product,permutations
from collections import Counter
from math import comb
DIR=Path(__file__).resolve().parent
sys.path.insert(0,str(DIR))
from geometry import V,ALL,E,ADD,NEG,DOT,PAIRS,image,enc,check,symmetries,copies
from pairs import A

def gap():
    exterior=[i for i in ALL if i and i not in A]
    B={y:sum(1<<x for x in A if NEG[ADD[y][x]] in A) for y in exterior}
    check(all(m.bit_count()==20 for m in B.values()))
    check(all(NEG[x] in A for x in A))
    ns={y:set() for y in exterior}
    for y,z in combinations(exterior,2):
        t=(B[y]&B[z]).bit_count()
        check(t<=5)
        if t==5:
            w=NEG[ADD[y][z]]
            check(w in A and not ((B[y]|B[z])>>w)&1)
            ns[y].add(z)
            ns[z].add(y)
    def compatible(y,others):
        # Vsak poln sosed zahteva vseh pet skupnih krajišč.
        mask=0
        for z in others:mask|=B[z]
        mask&=B[y]
        while mask:
            i=mask&-mask
            mask-=i
            if (mask>>NEG[ADD[y][i.bit_length()-1]])&1:return False
        return True

    for y in (1,13):
        # Predstavnika orbit, preverjena v generate().
        triangles=0
        for i,j in combinations(ns[y],2):
            if not compatible(y,(i,j)):continue
            u=B[y]&B[i]&B[j]
            check(u!=0)
            if j in ns[i] and compatible(i,(y,j)) and compatible(j,(y,i)):
                check(u.bit_count()==5)
                triangles+=1
                check(not any((B[z]&u)==u for z in ns[y]-{i,j}))
        for t in combinations(ns[y],3):
            if not compatible(y,t):continue
            for z in set.intersection(*(ns[i] for i in t))-{y}:
                check(not (compatible(z,t) and all(compatible(i,(y,z)) for i in t)))
        print("Predstavnik",y,"dopustni trikotniki v okolici",triangles)
    # Na petih ogliščih brez skupnega roba trikotnikov je največ šest robov.
    # Pri šestih je prisoten trikotnik s sosedom ali K(2,3).
    edges=list(combinations(range(5),2))
    for mask in range(1<<10):
        if mask.bit_count()<6:continue
        adj=[set() for _ in range(5)]
        for r,(i,j) in enumerate(edges):
            if mask>>r&1:adj[i].add(j);adj[j].add(i)
        if any(len(adj[i]&adj[j])>=2 for i,j in edges if j in adj[i]):continue
        check(mask.bit_count()==6)
        check(any(len(adj[i]&adj[j])>=3 for i,j in edges) or
              any(j in adj[i] and adj[i]&adj[j] and len(adj[i])>=3 for i,j in permutations(range(5),2)))
    print("Zunanji pari s petimi skupnimi krajišči",sum(map(len,ns.values()))//2)
    for n in range(99,113):
        keep=[]
        for d in range(1,19):
            k=n+d-112
            if k<=0 or d<10:continue
            s,r=divmod(10*k,d)
            low=d*comb(s,2)+r*s
            # Število polnih parov mora doseči vsaj need.
            need=low-4*comb(k,2)
            if need>comb(k,2) or 4*need>k*(k+1):continue
            if k==2 and d<=15:continue  # Potrebujemo še -y-z.
            if k==4 and need>=5:continue
            if k==5:
                if need>6:continue
                if need==6 and s+int(r>0)<=3:continue
            if k==3 and d<=16:
                # Pri 0 ali 1 polnem paru je unija velika vsaj 17,
                # pri dveh vsaj 30-14+1, pri treh natanko 30-15+5.
                continue
            keep.append((d,k))
        print("Velikost",n,"preostali (izbrisi, dodatki)",keep)
        check(keep==([(113-n,1)] if n<=103 else []))

def group():
    # Rang vrednotenja vseh 21 homogenih kvadratnih monomov na A.
    piv={}
    for x in A:
        row=[V[x][i]*V[x][j]%3 for i,j in [(i,i) for i in range(6)]+PAIRS]
        for j,c in enumerate(row):
            if not c:continue
            if j in piv:
                row[:]=[(a-c*b)%3 for a,b in zip(row,piv[j])]
            else:
                piv[j]=[c*a%3 for a in row]
                break
    check(len(piv)==20)
    frames,perms,signs=symmetries()
    check(len(copies())==648)
    mats=[]
    for f in frames:
        for p in perms:
            u=[f[j] for j in p]
            mats.extend(tuple(x if a==1 else NEG[x] for x,a in zip(u,s)) for s in signs)
    check(len(set(mats))==80640)
    return mats

def stabilizers():
    mats=group()
    left=set(ALL)-set(A)-{0}
    while left:
        y=min(left)
        nz=[(j,c) for j,c in enumerate(V[y]) if c]
        orb=set()
        stab=[]
        for m in mats:
            z=0
            for j,c in nz:z=ADD[z][m[j] if c==1 else NEG[m[j]]]
            orb.add(z)
            if y==z:stab.append(image(m))
        check(orb<=left and len(orb)*len(stab)==len(mats))
        print("Zunanji predstavnik",y,"orbita",len(orb),"stabilizator",len(stab),flush=True)
        left-=orb
        yield y,stab

def deletions(y,d):
    sec=[(a,b) for a,b in combinations(A,2) if NEG[ADD[a][b]]==y]
    check(len(sec)==10 and len(set(sum(sec,())))==20)
    for t in product(*sec):
        if d==10:
            yield tuple(sorted(t))
        else:
            for x in A:
                if x not in t:
                    yield tuple(sorted(t+(x,)))

def generate():
    lines=[]
    totals=Counter()
    orbits=list(stabilizers())
    check([y for y,_ in orbits]==[1,13])
    for y,stab in orbits:
        for d in (10,11):
            n=113-d
            allsets=sorted(set(deletions(y,d)))
            check(len(allsets)==(1024 if d==10 else 1024*92+10*512))
            remaining=set(allsets)
            hist=Counter()
            for s in allsets:
                if s not in remaining:continue
                orbit={tuple(sorted(m[x] for x in s)) for m in stab}
                check(orbit<=remaining and s==min(orbit))
                remaining-=orbit
                lines.append(' '.join(map(str,(n,y,len(orbit),*s))))
                hist[len(orbit)]+=1
            check(not remaining)
            totals[n]+=sum(hist.values())
            print(n,y,"razredov",sum(hist.values()),"dolžine orbit",sorted(hist.items()),flush=True)
    print("Skupaj afinih razredov s točno enim dodatkom",totals)
    return '\n'.join(lines)+'\n'

def sharp():
    pts=(DIR/'kapa98.txt').read_text('ascii').splitlines()
    check(all(len(x)==6 and set(x)<=set('012') for x in pts))
    C={int(x,3) for x in pts}
    check(len(C)==len(pts)==98 and len(C&set(A))==96)
    check(all(NEG[ADD[x][y]] not in C for x,y in combinations(C,2)))
    print("Ostrina pri",len(C),"točkah, točk zunaj",len(C-set(A)))

def verify():
    sharp()
    gap()
    actual=generate()
    check(actual==(DIR/'razredi.txt').read_text('ascii'))

if __name__=='__main__':verify()
