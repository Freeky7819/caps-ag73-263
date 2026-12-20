"""Cena trojic izbrisanih krajišč za 15 in 16 izbrisov."""
from math import comb
from functools import lru_cache

@lru_cache(None)
def lines():
    out=[]
    for e in (15,16):
        for a in range((e+1)//2,e+1):
            b=e-a
            group=[]
            for p in range(1,101):
                q=100-p
                budget=5*(p*comb(a,3)+q*comb(b,3))
                costs=[min(p*comb(r,3)+q*comb(m-r,3)
                           for r in range(max(0,m-b),min(m,a)+1)) for m in range(13)]
                group.append((budget,costs))
            out.append((12+e,group))
    return out

@lru_cache(None)
def need(c6,c8,c9):
    # Če izgine 12+e vsot, jih mora biti vsaj toliko med poceni (m <= 11).
    args=c6,c8,c9
    total=30
    for target,group in lines():
        c6,c8,c9=(min(x,target) for x in args)
        best=0
        for budget,cost in group:
            k=0
            remaining=target*cost[12]-budget
            for cnt,level in ((c6,0),(c8-c6,7),(c9-c8,9),(target-c9,10)):
                if remaining<=0:break
                saving=cost[12]-cost[level]
                t=min(cnt,(remaining+saving-1)//saving) if saving else cnt
                k+=t
                remaining-=t*saving
            if remaining>0:k=30
            best=max(k,best)
            if best>=total:break
        total=min(total,best)
    return total
