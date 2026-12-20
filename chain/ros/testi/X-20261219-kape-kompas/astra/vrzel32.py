"""Lega težišča in 25 prečnih parov. Predhodnika sta sekante.py in precni.py."""
from pathlib import Path
from math import comb
from itertools import combinations
from concurrent.futures import ProcessPoolExecutor
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sekante import A,N,V,P,S,DELTA,sets,seeds,capcrit,jpair,orbits,group,check,vh
from meja import cen


def rows(r,g,e):
    m=103-2*r
    for d in range(23):
        for u in range(m+1):
            z=2*d+u
            if z>45 or (z>40 and d>10) or (z>42 and d>5):continue
            for v in range((m-u)//2+1):
                w=m-u-v
                x,y=r-d+w,r-d+v
                if x>45 or (x>=41 and r-d>25):continue
                if r==33 and x>=42 and (z>=40 or (z<=21 and r-d==25)):continue
                f,h=vh((x,y,z))
                R=[364*int((w-v)%3!=0)-243*g,364*cen((x,y,z))-121*103-243*e,
                   364*f-103*313,364*h-103*(729-103**2),364*vh((u,v,w))[1]-m*(729-m*m)]
                for i,j in [(0,1),(0,2),(1,0),(1,1),(2,0),(2,1),(3,0),(1,2),(0,3)]:
                    R.append(364*comb(d,i)*comb(u,j)-[0,121,40,13][i+j]*comb(r,i)*comb(m,j))
                yield R


def full(Z):
    T,D=sets(Z)
    check({x for x in V if not T[x]}==set(S))
    excess=min((u|v).bit_count() for u,v in combinations([q for q in D if q],2))-(len(Z)-25)
    check(excess>0 and not capcrit(Z,set(P),set(S),14,13))
    j=max(jpair(Z,33).values())
    check(j+22<40)
    return excess,j


def exception():
    Z=DELTA
    T,D=sets(Z)
    check(D.count(0)==7)
    for loss in range(21,30):check(not seeds(D,33,42,loss))
    ban=[sum(1<<A[x][y] for y in Z) for x in V]
    sizes=[]
    def pairs(C,Q,t,b):
        if len(C)==16:
            if all(N[A[x][y]] not in C for x,y in combinations(C,2)):
                sizes.append(b.bit_count())
            return
        for i,v in enumerate(Q):
            if len(C)+2*(len(Q)-i)<16:break
            w=t|T[v]|T[N[v]]
            U=[y for y in Q[i+1:] if (w|T[y]|T[N[y]]).bit_count()<=17]
            pairs(C+[v,N[v]],U,w,b&~ban[v]&~ban[N[v]])
    pairs([],[x for x in V if x<N[x] and (T[x]|T[N[x]]).bit_count()<=17],0,(1<<243)-1)
    check(max(sizes)<40)
    print('Δ, osmeric',len(sizes),'največ prostih mest',max(sizes),flush=True)


def verify(jobs):
    C=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    keys={(r,g,e) for r in (33,34) for g,e in ((0,0),(1,0),(1,1))}
    for r,g,e,n,peak,W in C:
        keys.remove((r,g,e))
        check(len(W)==14 and all(type(x)==int for x in W) and min(W[-2:])>=0)
        vals=[sum(x*w for x,w in zip(X,W)) for X in rows(r,g,e)]
        check(len(vals)==n and max(vals)==peak<0)
        print('r g e',r,g,e,'profilov',n,'maksimum',peak,flush=True)
    check(not keys)
    exception()
    group()
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for i in range(4):
            G=list(pool.map(full,orbits(i)))
            print('Velikost',45-i,'pregledanih',len(G),'najmanjši presežek',min(a for a,b in G),
                  'največ zunaj S',max(b for a,b in G),flush=True)
    print('Ob vhodih SEKANTE.md je pri oddaljenih 103/104-kapah r(p) <=',min(x[0] for x in C)-1)


if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
