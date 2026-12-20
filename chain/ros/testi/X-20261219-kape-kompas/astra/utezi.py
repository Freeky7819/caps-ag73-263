"""Nujne frekvence oddaljenih rezov. Standardna knjižnica in celoštevilske cene."""
from pathlib import Path
import sys
import json
from math import comb
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parent))
from meja import cen,critical,profiles,vh,check,SECOND,LIMIT,many

def forms():
    # Porazdelitve vrednosti vseh diagonalnih kvadratnih form na 7-spremenljivkah.
    possibilities={(1,0,0)}
    for j in range(7):
        possibilities={tuple(q[i]+2*q[(i-a)%3] for i in range(3))
                       for q in possibilities for a in range(3)}
    check(len(possibilities)==15)
    return sorted((b//2,c//2) for a,b,c in possibilities)

def branches(n,P):
    if n%3:
        F=[(cen(p),int((n-cen(p))%3==1),int((n-cen(p))%3==2)) for p in P]
        for i in (0,1):
            for b,c in forms():
                yield F,(364*n+729*i,b,c)
    else:
        F=[(int((p[0]-p[1])%3!=0),int(-p[0]%3==1),int(-p[0]%3==2)) for p in P]
        yield [(x,) for x,y,z in F],(729,)
        for b,c in forms():
            yield F,(0,b,c)

def data(n,P,far,required):
    first=[int(far(p)) for p in P]
    dist=[max(required(p),v*(p[1]-83)) for v,p in zip(first,P)]
    sub=[v*comb(p[1],99) for v,p in zip(first,P)]
    C=set(critical(n,105,7,P)) if n==272 else set()
    for F,T in branches(n,P):
        rows=[(1,*vh(p),*f) for p,f in zip(P,F)]
        rhs=(1093,n*(2187-n)//2,n*(2187-n*n),*T)
        for goal in (first,dist,sub):
            if n==272 and goal is sub:
                # Pri 105-kršitvi zadošča ločen neposreden račun.
                # Sicer označimo natanko 17 kritičnih smeri s 104-kršitvijo.
                count=min(many(n,set(P)-{(105,105,62)},C-{(105,105,62)}),SECOND+1)
                take=[j for j,p in enumerate(P) if p in C and 104 in p]
                check(count==17 and all(sub[j]<=comb(104,99) for j in take))
                M=[(*r,0) for r in rows]+[(*rows[j],1) for j in take]
                yield M,(*rhs,count),sub+[comb(104,99)]*len(take)
            else:
                yield rows,rhs,goal

def bound(n,P,far,required,cert):
    out=[[] for i in range(3)]
    it=iter(cert)
    for i,(rows,rhs,goal) in enumerate(data(n,P,far,required)):
        w=next(it)
        check(len(w)==len(rhs) and all(type(y) is int for y in w))
        def dot(row):return sum(u*v for u,v in zip(row,w))
        scale=10**10
        check(all(dot(r)<=scale*z for r,z in zip(rows,goal)))
        out[i%3].append(-(-dot(rhs)//scale))
    check(next(it,None) is None)
    a,d,s=map(min,out)
    if n==272:
        C=set(critical(n,105,7,P))
        check(min(LIMIT+1,many(n,P,C))==8)
        s=min(s,comb(105,99)+7*comb(104,99))
    print(n,"smeri z oddaljenim rezom",a,"vsota razdalj",d,"različne oddaljene 99-podkape",s)
    return a,d,s

def certificate():
    return json.loads(Path(__file__).with_name('cene.json').read_text('ascii'))
