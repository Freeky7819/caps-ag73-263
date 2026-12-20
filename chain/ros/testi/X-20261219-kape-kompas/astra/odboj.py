"""Geometrija petrazsežnih celic. Uporablja klasifikacijo 45 in 112, glej ODBOJ.md."""
import sys
from pathlib import Path
from itertools import combinations, product
from collections import Counter
from functools import lru_cache

sys.path.insert(0,str(Path(__file__).resolve().parent))
import stars as p
from meja import check

def common45():
    # Pri skupnih vsaj 37 točkah ima presek že vse razlike zunaj S.
    hist=Counter(p.A[x][p.N[y]] for x in p.P for y in p.P)
    check(Counter(hist[t] for t in p.V)=={0:22,9:220,45:1})
    check(set(p.S)=={t for t in p.V if not hist[t]})
    mirror=Counter(p.A[x][y] for x in p.P for y in p.P)
    check(max(mirror.values())==10)
    # allchoices izračuna vse translacijske razrede pri istem S.
    other=[]
    for y in p.allchoices():
        freq=Counter(p.A[x][p.N[t]] for x in p.P for t in y)
        other.extend(a for a in freq.values() if a<45)
    check(max(other)<37)
    print('Dve 45 pri istem S, različni',max(other),'zrcalni',max(mirror.values()))

def common36():
    from geometry import ADD,NEG,P,DOT
    from pairs import A
    peak=[0,0,0]
    count=0
    for u in P:
        d=DOT[u]
        mid={v for v in A if d[v]==0}
        if len(mid)==22:continue
        check(len(mid)==40 and all(NEG[v] in mid for v in mid))
        for i in (1,2):
            x=[v for v in A if d[v]==i]
            check(len(x)==36)
            edges={}
            for r,s in combinations(x,2):
                z=NEG[ADD[r][s]]
                check(d[z]==i and z not in x)
                edges.setdefault(z,[]).append((r,s))
            check(len(edges)==243-36)
            singles=Counter()
            twice=Counter()
            for e in edges.values():
                if len(e)==1:
                    singles.update(e[0])
                if len(e)==2:
                    for r,s in product(*e):twice[min(r,s),max(r,s)]+=1
            peak[1]=max(peak[1],max(singles.values(),default=0))
            for r,s in combinations(sorted(x),2):
                z=NEG[ADD[r][s]]
                a=singles[r]+singles[s]+twice[r,s]-(len(edges[z])==1)
                peak[2]=max(peak[2],a)
            count+=1
    check(count==616 and all(n<9+i for i,n in enumerate(peak)))
    print('Slojev 36',count,'dopustnih zunanjih po 0,1,2 izbrisih',peak)

@lru_cache(None)
def ray(x,y,z,plus):
    # 0 brez sklepa, 1 posebna z veliko celico x, 2 navadna.
    # Dodatek e je zgornja meja števila točk zunaj 112-kape.
    r,s,u=sorted((x,y,z),reverse=True)
    n=r+s+u
    sure=n>=103 or (n==102 and (r>42 or s>41 or (r==42 and s>40)))
    e=int(n<=103)
    if plus:
        sure|=n==101 and (s>41 or (r>=43 and s>40))
        if n>=99 and r+s>=88:
            sure=True
            e=0
    if not sure:return 0,0
    if u>23:return 2,e
    return int(x>23),e

def good(X,h,sp,mode):
    x,y,z=X
    central=mode=='central'
    double=mode in ('mirror','axis2')
    extra=mode=='axis2'
    a=b=0
    for i,r in enumerate(x):
        if sp and i==h:continue
        if not sp and i!=h and (central or r<=33):continue
        for j,s in enumerate(y):
            k=(-i-j)%3
            q,e=ray(r,s,z[k],extra)
            if sp:
                if q==2 and r>(36 if central else 33)+e:return False
                if double and q==1 and r>=37+e:
                    if s>23:
                        if a&(1<<j):return False
                        a|=1<<j
                    if z[k]>23:
                        if b&(1<<k):return False
                        b|=1<<k
            elif q==1 and r>(25 if i==h else 33)+e:return False
    return True

if __name__=='__main__':
    common45()
    common36()
