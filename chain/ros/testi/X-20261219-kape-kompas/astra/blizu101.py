"""Pri N=262 ni smeri z dvema bližnjima nivojema po vsaj 101. Glej BLIZU101.md."""
from pathlib import Path
import sys
import json
from math import comb

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from vrh263 import v,check,R,m,sieve,limits,restore


from dve102 import histogram


def marked(n,k,f):
    if k=='B':return histogram(n,f),1
    F=restore(n,f)
    return lambda x:F(x,0),comb(112-n,6)


def branch(data):
    raw,k,l,count,w,f=data
    a,b,c=t=tuple(raw)
    check(count>0 and all(type(q)==int for q in w+f))
    split=len(v.tables(a)[0]) if k=='B' else 32
    fx,dx=marked(a,k,f[:split])
    fy,dy=marked(b,l,f[split:])
    cost,coefs,flag=v.params(t,k,l,w,[])
    check(flag)
    X,Y,Z=v.full_rows(t,k,l)
    choose=sieve(Z,int(k=='B'),True)
    both=(a==b==101 and k==l=='M')
    check(all((y[0]<=23)==(min(y)<=23) for y in Y))
    check(all((x[0]<=23)==(min(x)<=23) for x in X))
    valid=0
    peak=None
    for sx in (0,1):
        xs=[x for x in X if (x[0]<=23)==sx]
        ys=[(y,int(y[0]<=23)) for y in Y]
        ys=[(y,sy,cost(1,y,sx,sy)+dx*fy(y)) for y,sy in ys]
        zs=[[(z,cost(2,z,sx,sy)) for z in Z] for sy in range(2)]
        for x in xs:
            r,s,h=x
            cx=[cost(0,x,sx,sy)+dy*fx(x) for sy in range(2)]
            d0,d1,d2=coefs(x,sx)
            for y,sy,py in ys:
                alive=choose(x,y,sx)
                if both:alive&=choose(y,x,sy)
                if not alive:continue
                p,q,j=y
                c0,c1,c2=d0*p+d1*j+d2*q,d0*j+d1*q+d2*p,d0*q+d1*p+d2*j
                base=cx[sy]+py
                vv=zs[sy]
                while alive:
                    bit=alive&-alive
                    alive-=bit
                    z,pz=vv[bit.bit_length()-1]
                    val=base+pz+c0*z[0]+c1*z[1]+c2*z[2]
                    valid+=1
                    if val>=0:raise ValueError((t,k,x,y,z,val))
                    if peak is None or val>peak:peak=val
    check(count==valid,(t,k,count,valid))
    print(t,k,l,'mrež',valid,'maksimum',peak,flush=True)
    return valid,peak



def verify():
    N=262
    P=[p for p in m.profiles(N,112) if p[1]==101]
    L=limits()
    jobs=set()
    for a,b,c in P:
        for i in range(1+int(a<=103)):
            for j in (0,1):
                if a==b and i>j:continue
                d=224-a-b+i+j
                if c>27 and (d<=16 or d in L and L[d]<c):continue
                jobs.add(((a,b,c),'B' if i else 'M','B' if j else 'M'))
    data=json.loads((ROOT/'blizu101.json').read_text('ascii'))
    check(len(data)==len(jobs) and {(tuple(t),k,l) for t,k,l,*_ in data}==jobs)
    out=[branch(row) for row in data]
    print('Profilov',len(P),'vej s cenami',len(data),'mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    print('Pri',N,'točkah in drugem nivoju velikosti 101 je vsaj en od obeh velikih nivojev oddaljen.')


if __name__=='__main__':
    verify()
