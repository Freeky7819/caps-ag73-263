"""Dve 45-kapi z do dvema izbrisoma v skupnem sistemu koordinat."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stars import *
from itertools import combinations

def scan(chunk):
    stats=Counter()
    for m in chunk:
        f=matrix(m)
        same={f[i] for i in S}==set(S)
        for t in allchoices():
            y=tuple(f[i] for i in t)
            lookup=[0]*243
            for j,u in enumerate(y):lookup[u]=BIT[j+45]
            for x,shifts,sub in prep():
                packed=sum(map(shifts.__getitem__,y))
                w=((128+2)*U-packed)&FLAG
                if w.bit_count()<10:
                    stats['malo']+=1
                    continue
                if same and key(x)==key([N[i] for i in y]):
                    stats['zrcalo']+=1
                    continue
                zero=(128*U-packed)&FLAG
                single=((129*U-packed)&FLAG)^zero
                if zero.bit_count()>=10:raise ValueError((m,x,y,zero.bit_count()))
                if (single|zero).bit_count()<11 and w.bit_count()<12:
                    stats['malo2']+=1
                    continue
                n=zero.bit_count()
                w^=zero
                c=Counter()
                pairs=Counter()
                while w:
                    r=w&-w
                    w-=r
                    z=(r.bit_length()-1)//8
                    nodes=[(i,lookup[v].bit_length()-1) for i,v in enumerate(sub[z]) if lookup[v]]
                    if r&single:
                        a,b=nodes[0];c[a]+=1;c[b]+=1;pairs[a,b]-=1
                    else:
                        l,k=nodes
                        for h in l:
                            for j in k:pairs[min(h,j),max(h,j)]+=1
                check(n+max(c.values(),default=0)<11)
                if n+sum(sorted(c.values(),reverse=True)[:2])>=12 or n+sum(sorted(c.values(),reverse=True)[:2])+max(pairs.values(),default=0)>=12:
                    bad=[(a,b) for a,b in combinations(range(90),2) if c[a]+c[b]+pairs[a,b]+n>=12]
                    if bad:raise ValueError((m,x,y,n,bad[:4]))
                stats['robovi']+=1
    return stats

def verify(workers):
    ms=[tuple(map(int,l.split())) for l in Path(__file__).with_name('okviri.txt').read_text().splitlines()]
    stats=Counter()
    with ProcessPoolExecutor(workers) as pool:
        for r in pool.map(scan,(ms[i:i+48] for i in range(0,len(ms),48))):
            stats+=r
    print(stats)
    check(sum(stats.values())==len(ms)*22**2 and stats['zrcalo']==22)
    print('Za nezrcalni par in 0 <= e <= 2 največ 9+e lukenj.')
if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
