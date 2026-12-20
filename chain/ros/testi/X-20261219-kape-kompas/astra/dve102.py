"""Pri 262 točkah nobena smer nima dveh nivojev z vsaj 102. Glej DVE102.md."""
from pathlib import Path
import sys
import json
from math import comb

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from vrh263 import v,check,R,m,sieve,limits,restore


def histogram(n,f):
    K,H=v.tables(n)
    check(len(K)==len(f) and all(type(q)==int for q in f))
    lo=min(v.dot(f,h) for h in H)
    check(lo>=0)
    print('  Velikost',n,'histogramov',len(H),'najmanjša vsota',lo,flush=True)
    table={k[1:]:q for k,q in zip(K,f,strict=True)}
    check(len(table)==len(K))
    def price(x):
        i,j,h=x
        return table[i,max(j,h),min(j,h)]
    return price


def branch(data,bad=frozenset()):
    raw,k,count,w,f=data
    a,b,c=t=tuple(raw)
    check(k in ('M','B') and count>0)
    split=len(f)-len(v.tables(b)[0])
    check(split>0 and all(type(q)==int for q in w+f))
    if k=='B':
        fx=histogram(a,f[:split])
        mul=1
    else:
        F=restore(a,f[:split])
        fx=lambda x:F(x,0)
        mul=comb(112-a,6)
    fy=histogram(b,f[split:])
    cost,coefs,flag=v.params(t,k,'B',w,[])
    check(flag)
    X,Y,Z=v.full_rows(t,k,'B')
    choose=sieve(Z,int(k=='B'),True)
    check(all((y[0]<=23)==(min(y)<=23) for y in Y))
    check(all((x[0]<=23)==(min(x)<=23) for x in X))
    valid=0
    peak=None
    for sx in (0,1):
        xs=[x for x in X if (x[0]<=23)==sx]
        ys=[(y,int(y[0]<=23)) for y in Y]
        ys=[(y,sy,cost(1,y,sx,sy)+mul*fy(y)) for y,sy in ys]
        zs=[[(z,cost(2,z,sx,sy)) for z in Z] for sy in range(2)]
        for x in xs:
            r,s,h=x
            cx=[cost(0,x,sx,sy)+fx(x) for sy in range(2)]
            d0,d1,d2=coefs(x,sx)
            for y,sy,py in ys:
                alive=choose(x,y,sx)
                if not alive:continue
                p,q,j=y
                c0,c1,c2=d0*p+d1*j+d2*q,d0*j+d1*q+d2*p,d0*q+d1*p+d2*j
                base=cx[sy]+py
                vv=zs[sy]
                while alive:
                    bit=alive&-alive
                    alive-=bit
                    z,pz=vv[bit.bit_length()-1]
                    if bad and any(m.sort(tuple(x[i]+y[(i+h)%3]+z[(i-h)%3] for i in R)) in bad for h in R):continue
                    val=base+pz+c0*z[0]+c1*z[1]+c2*z[2]
                    valid+=1
                    if val>=0:raise ValueError((t,k,x,y,z,val))
                    if peak is None or val>peak:peak=val
    check(count==valid,(t,k,count,valid))
    print(t,k,'B','mrež',valid,'maksimum',peak,flush=True)
    return valid,peak


def verify():
    N=262
    P=[p for p in m.profiles(N,112) if p[1]>=102]
    L=limits()
    jobs=set()
    for a,b,c in P:
        for i in range(1+int(a<=103)):
            for j in range(1+int(b<=103)):
                if a==b and i>j:continue
                d=224-a-b+i+j
                if c>27 and (d<=16 or d in L and L[d]<c):continue
                check(j==1)
                jobs.add(((a,b,c),'B' if i else 'M'))
    data=json.loads((ROOT/'dve102.json').read_text('ascii'))
    check(len(data)==len(jobs) and {(tuple(t),k) for t,k,*_ in data}==jobs)
    out=[branch(row) for row in data]
    print('Profilov',len(P),'vej s cenami',len(data),'mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    print('Pri vsaj',N,'točkah je v vsaki smeri drugi največji nivo velik največ',102-1)


if __name__=='__main__':
    verify()
