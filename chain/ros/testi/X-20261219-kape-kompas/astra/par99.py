"""Nezrcalne 45-kape z do tremi izbrisi. Preizkus do velikosti 99."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stars import *
from itertools import combinations,product

def positions(w):
    while w:
        r=w&-w
        yield (r.bit_length()-1)//8
        w-=r
def choose_holes(w,k):
    if len(w)<k:return False
    for i,j in combinations(w,2):
        z=N[A[i][j]]
        if z in w:
            if len(w)==k:return False
            return any(choose_holes(w-{p},k) for p in (i,j,z))
    return True
def search(zero,rest,maxd):
    if choose_holes(zero,9):return 0
    if not rest:return None
    # Izberi prvo dodatno prosto vsoto. Vsak njen rob zahteva svoj izbris.
    def visit(free,rows,budget):
        d=maxd-budget
        if len(free)>=9+d and choose_holes(free,9+d):return d
        if not budget or len(free)+len(rows)<10+d:return
        while rows:
            z,edges=rows.pop()
            if len(edges)>budget:continue
            for verts in product(*edges):
                v=set(verts)
                opened=free|{z}
                reduced=[]
                cap=budget-len(v)
                for q,old in rows:
                    rem=[e for e in old if e[0] not in v and e[1] not in v]
                    if not rem:opened.add(q)
                    elif len(rem)<=cap:reduced.append((q,rem))
                o=visit(opened,reduced,cap)
                if o is not None:return o
    return visit(zero,rest,maxd)

def scan(chunk):
    stats=Counter()
    for m in chunk:
        f=matrix(m)
        same={f[i] for i in S}==set(S)
        for t in allchoices():
            y=tuple(f[i] for i in t)
            lookup=[None]*243
            for j,u in enumerate(y):lookup[u]=j+45
            for x,shifts,sub in prep():
                packed=sum(map(shifts.__getitem__,y))
                w=(131*U-packed)&FLAG
                if w.bit_count()<9:
                    stats['malo']+=1
                    continue
                if same and key(x)==key([N[i] for i in y]):
                    stats['zrcalo']+=1
                    continue
                for d in (3,2,1,0):
                    w=((128+d)*U-packed)&FLAG
                    if w.bit_count()>=9+d:break
                else:
                    stats['malo2']+=1
                    continue
                zero=(128*U-packed)&FLAG
                free=set(positions(zero))
                rows=[]
                for z in positions(w^zero):
                    edges=[(i,lookup[v]) for i,v in enumerate(sub[z]) if lookup[v] is not None]
                    rows.append((z,edges))
                r=search(free,rows,d)
                stats['robovi']+=1
                if r is not None:
                    raise ValueError((m,x,y,r,free))
    return stats

def verify(workers):
    ms=[tuple(map(int,l.split())) for l in Path(__file__).with_name('okviri.txt').read_text().splitlines()]
    stats=Counter()
    with ProcessPoolExecutor(workers) as pool:
        for r in pool.map(scan,(ms[i:i+48] for i in range(0,len(ms),48))):
            stats+=r
    print(stats)
    check(sum(stats.values())==len(ms)*22**2 and stats['zrcalo']==22)
    print('Za nezrcalni par in 0 <= e <= 3 je tretja kapa velika največ 8+e.')
if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
