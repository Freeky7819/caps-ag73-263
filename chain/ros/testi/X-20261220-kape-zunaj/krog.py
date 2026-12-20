"""Vsi pogledi na isti šop. Izvedba s celimi števili, glej KROG.md."""
from functools import lru_cache
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'X-20261219-kape-kompas'/'astra'))
from meja import profiles, critical, fits6, sort, vh, check

T = (102, 102, 61)
R = range(3)
# vrh, prag za druge smeri, uteži za pet enačb ter osem neenačb
CENE = [
    (104,62,(-28994984,-592942,-10107866,-62729,-4503687,1242946646,62585,729,0,18408357,1773121,2449666,39252)),
    (103,70,(-30806206,-635651,-9307501,-29960,-4645029,1347830892,0,0,98248,20426043,178215,0,2918070)),
    (102,73,(-30429766,-625011,-8913490,-16888,-4617068,1473816146,0,0,81620,19961463,369685,0,2371863)),
]

def cena(G):
    x,y,z = G
    a,b,c = ((q[1]-q[2])%3 for q in G)
    v,h = vh(x)
    w,k = vh(y)
    u,f = vh(z)
    p = tuple(sum(x[i]*y[(-i-j)%3] for i in R) for j in R)
    e = [364*(v+w)-102*(729-102),364*(h+k)-204*(729-102**2),
         364*u-61*(729-61)//2,364*f-61*(729-61**2),
         364*sum(p[i]*z[i] for i in R)-121*102*102*61]
    def H(j):
        return 364*z[j%3]-121*61
    def D(j):
        return 30*(243-H(j))-1092*comb(z[j%3],2)+120*comb(61,2)+60*H(j)
    l = [2-364*((max(x)>=41)+(max(y)>=41)),
         2*D(c),2*(102*(243-H(c))-364*p[c]+121*102**2),
         D(c+a)+D(c+b),2*H(c+a+b),H(c+2*a)+H(c+2*b),
         H(c+2*a+b)+H(c+a+2*b),2*H(c+2*a+2*b)]
    return e+l

@lru_cache(None)
def rob(i,j):
    return {k for k in range(min(45,104-i-j)+1) if i+j+k<=102 or
            fits6((i,j,k),'hill',False) or (i+j+k==103 and fits6((i,j,k),'one',False))}

def mreze():
    P = profiles(265,112)
    B = {p for p in critical(265,112,7,P) if p[0]>102}
    X = [p for p in profiles(102,42) if p[1]<=40]
    for x in X:
        for u in X:
            if u>x:
                continue
            for y in ([u,u[::-1]] if u[0]>u[1]>u[2] else [u]):
                S = [set.intersection(*(rob(x[i],y[(-i-j)%3]) for i in R)) for j in R]
                for a in sorted(S[0]):
                    for b in sorted(S[1]):
                        if 61-a-b not in S[2]:
                            continue
                        z = (a,b,61-a-b)
                        views = [(x,y,z)]
                        count,top = 0,102
                        for r in R:
                            K = sorted(((x[i],y[(i+r)%3],z[(i-r)%3]) for i in R),key=sum,reverse=True)
                            p = tuple(map(sum,K))
                            if p in B or p[1]>=103:
                                break
                            top = max(top,p[0])
                            if p[0]==102 and p[1]>=99:
                                if any(max(q)>42 or sort(q)[1]>40 for q in K if sum(q)==102):
                                    break
                                count += 1
                                if p==T:
                                    views.append(K)
                        else:
                            yield top,count,views

def run():
    totals = [0]*len(CENE)
    low = [None]*len(CENE)
    for _,_,w in CENE:
        check(len(w)==13 and min(w[5:])>=0)
    for top,count,views in mreze():
        vec = list(map(sum,zip(*(cena(v) for v in views))))
        for i,(cap,t,w) in enumerate(CENE):
            if cap<top:
                continue
            gap = len(views)*10**9*(364*count-t)-sum(a*b for a,b in zip(w,vec))
            check(gap>0,(views,cap,gap))
            totals[i] += 1
            if low[i] is None or gap<low[i]:
                low[i] = gap
    for (cap,t,_),n,g in zip(CENE,totals,low):
        check(n>0)
        print(cap,n,g,t+2)

if __name__=='__main__':
    run()
