"""Pri N=262 in prvi H sta oba velika reza oddaljena. Glej H262.md."""
from pathlib import Path
import sys
import json
from itertools import permutations
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import trije263 as v
from trije263 import check,R,m
from izjema263 import profiles,extra

from center262 import verify as critical
H=(100,100,62)


def prices(t,k,l,w):
    check(len(w)==(24 if k=='M' else 26) and all(type(q)==int for q in w))
    lift=[]
    if k=='B':
        lift=w[9:19]
        check(min(lift[8:])>=0)
        w=w[:9]+w[19:]
    cost,coefs,flag=v.params(t,k,l,w,[])
    check(not flag)
    return cost,coefs,lift


def branch(row,C):
    t,k,l,count,lifts,w=row
    t=tuple(t)
    a,b,c=t
    cost,coefs,lift=prices(t,k,l,w)
    X,Y,Z=v.full_rows(t,k if k=='M' else 'A',l)
    if k=='B':X=profiles(a)
    else:X={x:[None] for x in X}
    bad={p for p in C if p>t}
    U=[[False]*113 for _ in range(113)]
    for p in m.profiles(262,112):
        if p in bad:continue
        for i,j,_ in permutations(p):U[i][j]=True
    bits=[[0]*46 for i in R]
    for j,z in enumerate(Z):
        for i,r in enumerate(z):bits[i][r]|=1<<j
    masks=[[[sum(bits[h][q] for q in v.allowed(i,j,103))
             for j in range(46)] for i in range(46)] for h in R]
    def choose(x,y,sp):
        live=-1
        for i in R:
            for j in R:live&=masks[(-i-j)%3][x[i]][y[j]]
        return live
    num=cnt=0
    peak=None
    for sp in (0,1):
        ys=[(y,cost(1,y,sp,0)) for y in Y]
        zs=[(z,cost(2,z,sp,0)) for z in Z]
        for x,hs in X.items():
            if (x[0]<=23)!=sp:continue
            r,s,u=x
            add=max(v.dot(lift,extra(a,x,h)) for h in hs) if lift else 0
            cx=cost(0,x,sp,0)+add
            d0,d1,d2=coefs(x,sp)
            for y,py in ys:
                alive=choose(x,y,sp)
                if not alive:continue
                p,q,h=y
                c0,c1,c2=d0*p+d1*h+d2*q,d0*h+d1*q+d2*p,d0*q+d1*p+d2*h
                base=cx+py
                rp,sq,rq,sh,rh,sp0=r+p,s+q,r+q,s+h,r+h,s+p
                while alive:
                    bit=alive&-alive
                    alive-=bit
                    z,pz=zs[bit.bit_length()-1]
                    l0,g,f=z
                    if not (U[rp+l0][sq+g] and U[rq+f][sh+l0] and U[rh+g][sp0+f]):continue
                    val=base+pz+c0*l0+c1*g+c2*f
                    num+=1
                    cnt+=len(hs)
                    if val>=0:raise ValueError((t,k,l,x,hs,y,z,val))
                    if peak is None or val>peak:peak=val
    check(num==count and cnt==lifts and num>0,(num,count,cnt,lifts))
    print(t,k,l,'mrež',num,'dvigov',cnt,'maksimum',peak,flush=True)
    return num,cnt,peak



def verify():
    C=critical()
    data=json.loads((ROOT/'h262.json').read_text('ascii'))
    jobs={(H,k,'D') for k in ('M','B')}
    check(H in C and len(data)==len(jobs) and {(tuple(t),k,l) for t,k,l,*_ in data}==jobs)
    out=[branch(row,C) for row in data]
    print('Mrež',sum(q[0] for q in out),'dvigov',sum(q[1] for q in out),'maksimum',max(q[2] for q in out))
    print('Pri prvi H odpadejo mešani pari. Ob BB262 sta oba velika reza oddaljena.')


if __name__=='__main__':
    verify()
