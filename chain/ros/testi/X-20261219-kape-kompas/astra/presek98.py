"""Presek 98-kape z dano Hillovo kapo. Glej PRESEK98.md."""
from pathlib import Path
from collections import Counter
from math import comb
from itertools import combinations
from concurrent.futures import ProcessPoolExecutor
import json
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from presek import seeds, step, sec, outside
from blizu import check, A, NEG, ADD
from lega import P, DOT


def small():
    # Popolnost vseh posebnih osrednjih nivojev preverimo neposredno.
    n=0
    check(len(A)==112 and len(P)==364)
    for u in P:
        x={p for p in A if DOT[u][p]==0}
        if len(x)!=22:continue
        n+=1
        hits={NEG[ADD[a][b]] for a,b in combinations(x,2)}
        check(not (x & hits) and x|hits=={i for i in range(729) if DOT[u][i]==0})
    check(n==56)
    print('Popolni mali nivoji',n,flush=True)
    return n


def zeros(C,D,edges,d,count,stats,mid):
    stats['m'+str(len(C))]+=1
    if count<=0:
        # Za potreben rep mora obstajati dovolj posameznih podaljšanj.
        stats['tail'+str(len(C))]+=1
        free=sum(step(C,D,edges,x,d) is not None for x in outside if x not in C)
        check(free<d-14-len(C))
        return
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
    k=d-14
    s,t=divmod(10*k,d)
    return (2*(d*comb(s,2)+s*t)+k-1)//k-3*(k-1)

def part(args):
    d,x,D=args
    data=[(sum(bool(e&D) for e in sec[y])-3,y) for y in outside if y!=x]
    high=sorted(((w,y) for w,y in data if w>0),reverse=True)
    mid=[y for w,y in data if w==0]
    stats=Counter()
    solve((x,),D,[],high,d,d-14,level(d),stats,mid)
    return stats



def verify(workers=1):
    certificate=json.loads((ROOT/'presek98.json').read_text('ascii'))
    starts=list(seeds())
    check(len(starts)==18 and set(certificate)=={str(d) for d in range(17,29)})
    jobs=[(d,x,D) for d in range(17,29) for x,D in starts]
    if workers==1:
        data=map(part,jobs)
        pool=None
    else:
        pool=ProcessPoolExecutor(workers)
        data=pool.map(part,jobs)
    try:
        for d in range(17,29):
            total=counter=0
            tails=[]
            for j in range(len(starts)):
                stats=next(data)
                tail=sum(v for k,v in stats.items() if str(k).startswith('tail'))
                if tail:tails.append([j,tail])
                total+=sum(stats.values())
                counter+=tail
                if d==28:print('Baza',j,'obiskov',sum(stats.values()),'repov',tail,flush=True)
            print('d',d,'k',d-14,'prag',level(d),'obiskov',total,'repov',counter,flush=True)
            check([level(d),total,tails]==certificate[str(d)])
        check(next(data,None) is None)
    finally:
        if pool:pool.shutdown()
    n=small()
    print('Pri preseku vsaj',112-max(d for d,_,_ in jobs),'ima 98-kapa zunaj največ',min(d-14 for d,_,_ in jobs)-1)
    print('V vsaj',n,'smereh je najmanjši nivo velik največ',22+2-1)


if __name__=='__main__':
    verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
