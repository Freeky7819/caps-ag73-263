"""Second, scalar check. Uses only Python's standard library.
All integer inequalities are checked afresh. dual.json supplies coefficients, not conclusions."""
from collections import Counter
from itertools import product
from pathlib import Path
from time import perf_counter
from functools import lru_cache
import json

if not __debug__: raise RuntimeError("Run without -O")
R=Path("rezultati")
L=10**7
# (threshold, minimum intersection, coefficient of z, minus coefficient of e,
#  coefficient of (3h-n), constant)
params={109:(43,17,1,17,0,0),108:(42,17,1,15,0,0),
        107:(42,17,1,16,0,0),106:(42,16,1,16,9,-1),
        105:(41,16,1,15,0,0),104:(41,16,1,15,9,32),
        103:(41,16,16,255,144,-17)}

def E(n,q=729):return n*(q-n)//2
def Z(n,q=729):return n*(n*n-q)//2
def ez(a,b,c):
    # Alternative symmetric polynomials from the real and imaginary parts
    x=2*a-b-c
    y=b-c
    assert (x*x+3*y*y)%4==0 and (9*x*y*y-x**3)%8==0
    return (x*x+3*y*y)//4,(9*x*y*y-x**3)//8
def center(n,a,b,c):
    assert n%3
    return a if (b-c)%3==0 else b if (a-c)%3==0 else c
def prof(n,maxpart=45):
    return [(a,b,n-a-b) for a in range(maxpart+1) for b in range(a+1) if b>=n-a-b>=0]
@lru_cache(None)
def g(n,a,b,c):
    _,_,A,B,C,K=params[n];e,z=ez(a,b,c)
    return A*z-B*e+K+(C*(3*center(n,a,b,c)-n) if C else 0)
def lower(n):
    _,_,A,B,C,K=params[n]
    return A*Z(n)-B*E(n)-C*n+364*K
def bound(n,cap=None):
    t,d,*_=params[n]
    types={}
    for a,b,c in prof(n):
        gain=g(n,a,b,c)
        if gain<=0 or (cap is not None and gain>cap):continue
        sizes=[u for u in (a,b,c) if u>=t]
        assert len(sizes) in (1,2)
        p=(len(sizes),sum(sizes))
        types[p]=max(types.get(p,(0,0,0)),(gain,a,b))
    # Enumerate reachable prefix multiplicities with a fixed global bound on m.
    # Use one new direction per step. Every prefix must satisfy the incidence inequality.
    mmax=n*(46-d)//(t*t-n*(d-1))
    DP={(0,0,0):0}
    for (k,l),(val,a,b) in sorted(types.items(),key=lambda z:z[1],reverse=True):
        new=DP.copy()
        frontier=DP
        for _ in range(mmax//k):
            layer={}
            for (m,s,w),gain in frontier.items():
                M=m+k;S=s+l;W=w+k*(k-1)
                if M>mmax:continue
                u=S//n
                if 2*u*S-n*u*(u+1)>(d-1)*(M*(M-1)-W):continue
                key=(M,S,W)
                layer[key]=gain+val
                new[key]=max(new.get(key,0),gain+val)
            if not layer:break
            frontier=layer
        DP=new
    return max(DP.values()),len(DP)

def spectra(h):
    rows=[]
    for s in (R/f's{h}.txt').read_text().splitlines():
        counts=Counter()
        for p in map(int,s.split()):
            x,y=divmod(p,100)
            assert 20>=x>=y>=h-x-y>=0
            counts[x,y,h-x-y]+=1
        assert sum(counts.values())==121
        for i,sig in enumerate([E(h,243),Z(h,243)]):
            assert sum(v*ez(*X)[i] for X,v in counts.items())==sig
        rows.append(counts)
    return rows

def check_q(weights):
    # Directly enumerate one representative of each diagonal form up to coordinate permutation.
    pts=[x for x in product(range(3),repeat=6) if any(x) and next(y for y in x if y)==1]
    assert len(pts)==364
    hist=set()
    for r in range(7):
        for s in range(7-r):
            c=Counter((sum(v*v for v in x[:r])-sum(v*v for v in x[r:r+s]))%3 for x in pts)
            hist.add(tuple(c[i] for i in range(3)))
    assert set(weights)==hist
    assert lower(103)+144*729>0
    for H in sorted(hist):
        u,v=weights[H];mx=[None]*3
        for a,b,c in prof(103):
            value=g(103,a,b,c)
            if value>0:continue
            h=center(103,a,b,c);j=(103-h)%3
            p=L*value-u*ez(a,b,c)[0]-v*(3*h-103)
            if mx[j] is None or mx[j]<p:mx[j]=p
        gap=L*lower(103)-u*E(103)+103*v-sum(t*y for t,y in zip(mx,H))
        print("Q",*H,"gap",gap)
        assert gap>0

def check_local(a,b,coeff):
    n=103;c=n-a-b
    maxg=g(n,a,b,c);assert maxg>0
    U=bound(n,maxg)[0]-maxg
    AS=spectra(a)
    A=sorted(set().union(*AS))
    B=sorted(set().union(*spectra(b))) if b>=40 else prof(b,20)
    # Two orientations of B modulo cyclic shifts. C runs over all three labelled levels.
    Y=[t for v in B for t in (v,(v[0],v[2],v[1]))]
    C=[(i,j,c-i-j) for i in range(21) for j in range(21) if 0<=c-i-j<=20]
    target=(E(b,243),Z(b,243),E(c,243),Z(c,243),E(n)-ez(a,b,c)[0],lower(n)-maxg)
    assert coeff[-1]>=0
    m={};panels=0
    # Compute the three profiles as column, diagonal, antidiagonal sums.
    for X in A:
        for y in Y:
            cap=[40 if X[i]>=16 else 45 for i in range(3)]
            ec1,zc1=ez(*y)
            for z in C:
                H0=(X[0]+y[0]+z[0], X[1]+y[1]+z[1], X[2]+y[2]+z[2])
                H1=(X[0]+y[1]+z[2], X[1]+y[2]+z[0], X[2]+y[0]+z[1])
                H2=(X[0]+y[2]+z[1], X[1]+y[0]+z[2], X[2]+y[1]+z[0])
                H=(H0,H1,H2)
                if any(max(H0[i],H1[i],H2[i])>cap[i] for i in range(3)):continue
                if b>=41 and any(y[i]>=16 and max(H0[i],H1[(i-1)%3],H2[(i-2)%3])>40 for i in range(3)):continue
                gs=[g(n,*h) for h in H]
                if max(gs)>maxg:continue
                panels+=1
                K=(ec1,zc1,*ez(*z),sum(ez(*h)[0] for h in H),sum(gs))
                v=L*sum(s for s in gs if s>0)-sum(t*u for t,u in zip(coeff,K))
                if X not in m or v<m[X]:m[X]=v
    const=sum(t*u for t,u in zip(coeff,target))-L*U
    margins=[const+sum(count*m[X] for X,count in row.items()) for row in AS if all(x in m for x in row)]
    print('LOCAL',a,b,c,'g0',maxg,'U',U,'rows_before_dedup',panels,'spectra',len(margins),'of',len(AS),'min_gap',min(margins,default='inf'),flush=True)
    assert all(v>0 for v in margins)
def check():
    print('n t d E Z G Pmax gap states positive time_s')
    for n in range(109,103,-1):
        tic=perf_counter();t,d,*_=params[n]
        u,num=bound(n);gap=lower(n)-u
        print(n,t,d,E(n),Z(n),lower(n),u,gap,num,sum(g(n,*p)>0 for p in prof(n)),f'{perf_counter()-tic:.6f}',flush=True)
        assert gap>0
    tic=perf_counter()
    # Optional second reduction used for the joint 105-106 search.
    save=params[106]
    params[106]=(41,16,1,14,0,0);g.cache_clear()
    ub,states=bound(106)
    print('EXTRA 106 41 16',E(106),Z(106),lower(106),ub,lower(106)-ub,states,f'{perf_counter()-tic:.6f}')
    assert ub<lower(106)
    params[106]=save;g.cache_clear()
    tic=perf_counter()
    print('103',*params[103][:2],E(103),Z(103),lower(103))
    pairs,q=json.loads((R/'dual.json').read_text())
    check_q({tuple(r[:3]):r[3:] for r in q})
    pairs={(r[0],r[1]):r[2:] for r in pairs}
    assert set(pairs)=={(a,b) for a,b,c in prof(103) if g(103,a,b,c)>0}
    for a,b in sorted(pairs,reverse=True):check_local(a,b,pairs[a,b])
    print("ALL EXACT",len(q),len(pairs),'sec103',perf_counter()-tic)
if __name__=='__main__':check()
