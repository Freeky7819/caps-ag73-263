"""Omejitev preseka ob vsaj d−13 zunanjih dodatkih. Predhodni test je blizu.py."""
import sys
from pathlib import Path
from math import comb
from itertools import combinations
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,str(Path(__file__).resolve().parent))
from blizu import A,ALL,ADD,NEG,stabilizers,deletions,check

bit=[0]*729
for j,x in enumerate(A):
    bit[x]=1<<j
outside=[x for x in ALL if x and not bit[x]]
sec={x:[] for x in outside}
for i,j in combinations(A,2):
    x=NEG[ADD[i][j]]
    if x:sec[x].append(bit[i]|bit[j])
check(all(len(E)==10 and sum(E).bit_count()==20 for E in sec.values()))

def seeds():
    for x,stab in stabilizers():
        remaining=set(deletions(x,10))
        while remaining:
            T=min(remaining)
            orbit={tuple(sorted(m[i] for i in T)) for m in stab}
            check(T in orbit and orbit<=remaining)
            remaining-=orbit
            yield x,sum(bit[i] for i in T)

def cover(edges,free):
    """Ima preostali graf pokritje z največ free oglišči?"""
    while edges:
        if free<=0:return False
        seen=shared=used=0
        for e in edges:
            shared|=seen&e
            seen|=e
            if not used&e:used|=e
        if used.bit_count()>2*free:return False
        if not shared:return True
        leaf=seen^shared
        if leaf:
            # Sosed lista vedno zadošča namesto lista.
            v=leaf&-leaf
            u=next(e^v for e in edges if e&v)
        else:
            u=shared&-shared
            adjacent=0
            for e in edges:
                if e&u:adjacent|=e^u
            if cover([e for e in edges if not e&adjacent],free-adjacent.bit_count()):
                return True
        edges=[e for e in edges if not e&u]
        free-=1
    return free>=0

def step(C,D,edges,x,d):
    for y in C:
        z=NEG[ADD[x][y]]
        if z in C:return None
        D|=bit[z]
    free=d-D.bit_count()
    if free<0:return None
    pool=edges+sec[x]
    mask=D
    for e in pool:
        if not mask&e:
            free-=1
            if free<0:return None
            mask|=e
    rest=[e for e in pool if not D&e]
    if len(C)>=3 and not cover(rest,d-D.bit_count()):return None
    return D,rest

def zeros(C,D,edges,d,count,stats,mid):
    stats['m'+str(len(C))]+=1
    check(count>0,"preostanek brez zahteve po ničelnih sosedih")
    if len(mid)<count:return
    opts=[]
    for x in mid:
        state=step(C,D,edges,x,d)
        if state:opts.append((x,state))
    xs=[x for x,s in opts]
    for j,(x,(L,pool)) in enumerate(opts):
        if len(xs)-j<count:break
        zeros(C+(x,),L,pool,d,count-1,stats,xs[j+1:])

def solve(C,D,edges,high,d,k,need,stats,mid):
    stats[len(C)]+=1
    if need<=0:
        zeros(C,D,edges,d,k-len(C)+need,stats,mid)
    if len(C)==k:return
    left=sum(w for w,x in high)
    for j,(w,x) in enumerate(high):
        if left<need:break
        left-=w
        state=step(C,D,edges,x,d)
        if state:
            L,pool=state
            solve(C+(x,),L,pool,high[j+1:],d,k,need-w,stats,mid)

def level(d):
    k=d-13
    s,t=divmod(10*k,d)
    return (2*(d*comb(s,2)+s*t)+k-1)//k-3*(k-1)

def part(args):
    d,x,D=args
    data=[(sum(bool(e&D) for e in sec[y])-3,y) for y in outside if y!=x]
    high=sorted(((w,y) for w,y in data if w>0),reverse=True)
    mid=[y for w,y in data if w==0]
    stats=Counter()
    solve((x,),D,[],high,d,d-13,level(d),stats,mid)
    return stats

def verify(workers):
    starts=list(seeds())
    check(len(starts)==18)
    last=18
    with ProcessPoolExecutor(workers) as pool:
        for d in range(19,29):
            stats=Counter()
            for h in pool.map(part,[(d,x,D) for x,D in starts]):
                stats+=h
            check(stats[1]==18)
            print("Izbrisi",d,"dodatki",d-13,"zahtevani presežek",level(d),stats,flush=True)
            last=d
    print("Ob blizu.py za vsaj 99 točk zadošča presek vsaj",112-last)

if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
