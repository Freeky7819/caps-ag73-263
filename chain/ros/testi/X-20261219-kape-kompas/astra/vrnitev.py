"""Dvojno zasedene premice. Glej VRNITEV.md. Samo standardna knjižnica."""
import sys
import json
from pathlib import Path
from collections import Counter
from itertools import product,combinations
from math import comb,isqrt
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stars import A,N,V,P
from face import DELTA,orbit
from lice18 import classes as eighteen
from sedemnajst import classes as seventeen
from meja import check,vh,profiles
from tipi41 import ABC,records


def free4(X):
    return set(range(81))-set(X)-{N[A[x][y]] for x,y in combinations(X,2)}


def clique(n):
    # Če nobena dva dodatka ne gresta skupaj, vse oznake parov pripadajo jedru.
    return (1+isqrt(1+8*n))//2


def large_profiles(q,d,w,k,m):
    # w izbranih prostih mest, vsako s po vsaj k sosedi.
    gap=q*k-d*w
    return [t for t in profiles(d,m) if gap<=0 or vh(t)[0]*(q-w)**2>=gap**2]


def cuts4():
    caps=seventeen()
    check(all(len(x)==17 for x in caps))
    free={}
    diff={}
    for d in range(14,18):
        h=max(len(free4(Y)) for X in caps for Y in combinations(X,d))
        if d==16:h=max(h,clique(d))
        if d in (14,15):
            # Če ni nadkape velikosti 17, ostane po enem dodatku le klika.
            for w in range(h+1,82-d):
                if large_profiles(81,d,w,w-1-clique(d+1),9):h=w
        free[d]=h
    caps=eighteen()
    for d in (18,19,20):
        free[d]=max(len(free4(x)) for x in caps)
        diff[d]=max(max(Counter(A[x][N[y]] for x in X for y in X if x!=y).values()) for X in caps)
        caps=[X+bytes([z]) for X in caps for z in free4(X)]
    check(not caps)
    print('V štirih razsežnostih, prosta mesta',free,'razlike',diff,flush=True)
    return free,diff


def secants(X):
    t=[[] for _ in V]
    for x,y in combinations(X,2):t[N[A[x][y]]].append((x,y))
    return t


def parents(X,d):
    # Vsa krajišča, ki jih je treba odstraniti za prvo zunanjo točko.
    t=secants(X)
    e=len(X)-d
    outside=[t[x] for x in V if x not in X]
    rows=[[1<<x|1<<y for x,y in v] for v in outside]
    h=0
    for v in outside:
        if len(v)>e:continue
        for T in product(*v):
            M=sum(1<<x for x in T)
            h=max(h,sum(sum(not (M&pair) for pair in z)<=e-len(v) for z in rows))
    return e+h


def budget(X):
    check(len(X)==len(set(X))==41)
    bypoint=Counter()
    one=Counter()
    two=Counter()
    covered=0
    for i,v in enumerate(secants(X)):
        if not v:continue
        check(i not in X)
        covered+=1
        if len(v)==1:one.update(v[0])
        if len(v)==2:two.update(tuple(sorted(z)) for z in product(*v))
        if len(v)<=3:
            for a,b in v:
                bypoint[a]+=6//len(v)
                bypoint[b]+=6//len(v)
    score=sorted(bypoint.values(),reverse=True)+[0]*3
    u=sorted(one.values(),reverse=True)+[0,0]
    best=max([sum(u[:2])]+[one[x]+one[y]+r for (x,y),r in two.items()])
    return [202-covered+e+gain for e,gain in enumerate((0,u[0],best,sum(score[:3])//6))]


def exceptional():
    raw=records()
    for z in ABC:yield bytes.fromhex(z)
    for i in range(0,len(raw),41):yield raw[i:i+41]
    shapes=orbit()
    X=shapes[0]
    for Y in shapes:
        remaining=set(range(81))-{N[A[x][y]] for x in X for y in Y}
        for z in remaining:yield list(X)+[81+y for y in Y]+[162+z]


def cuts5():
    # Popolnost družin iz DOPOLNITEV.md. Puščamo tudi podvojene primere.
    values=[budget(X) for X in exceptional()]
    other={41-i:max(v[i] for v in values) for i in range(4)}
    out={}
    for d in range(38,46):
        candidates=[parents(X,d) for X in (P,DELTA) if d<=len(X)]
        if d<=41:candidates.append(other[d])
        out[d]=max(candidates)
    print('Vsebovanost v 41 ali več, prosta mesta',out,'izjemnih zapisov',len(values),flush=True)
    return out


def cell_check(t,w,k,free,diff):
    a,b,c=t
    # z izbranih mest v najmanjši plasti, vsako z vsaj h sosedi v srednji.
    h=k-c-free[a]
    y=free[b]
    z=w-y-free[a]
    if z<1 or h<1:return False
    if h>y:return True
    # Vsak par prvih z mest ima največ diff[a] skupnih sosedov.
    # Veljavnost za vse z' >= z, tudi če je y le zgornja meja.
    return all(h*(i*h-y)>diff[a]*(i-1)*y for i in range(z,w+1))


def verify():
    cert=json.loads(Path(__file__).with_name('vrnitev.json').read_text('ascii'))
    n=cert['n']
    check(type(n)==int and n==102)
    free,diff=cuts4()
    out=cuts5()
    check([free[i] for i in range(14,21)]==cert['small'])
    check([out[i] for i in range(38,46)]==cert['large'])
    for d in range(38,46):
        check(2*d+out[d]<n)
        if d>=41:continue
        if d==40:check(2*d<n)
        if d==39:check(2*d+clique(d)<n)
        if d==38:
            w=n-2*d
            k=w-1-clique(d+1)
            rows=large_profiles(243,d,w,k,20)
            check([list(t) for t in rows]==cert['profiles'])
            for t in rows:check(cell_check(t,w,k,free,diff),t)
            print('Vrhov',w,'stopnja vsaj',k,'spektralnih profilov',len(rows))
    answer=min(out)-1
    print('Pri kapi velikosti vsaj',n,'v F3^6 je v vsaki smeri največ',answer,'dvojno zasedenih premic.')
    out[39]=max(out[39],clique(39))
    out[38]=w-1
    return out


if __name__=='__main__':verify()
