"""Pri a enako 102 ali 103 ohranimo le vsebovani X. Glej OBA103.md."""
from pathlib import Path
from itertools import permutations
from math import comb
from functools import lru_cache
import sys
import json

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

import vrh263 as earlier
from vrh263 import v,check,R,m,sieve
import center262

P=m.profiles(262,112)


def previous(C):
    B={p for p in P if p[1]>=102}|{p for p in C if p[0]>=104}
    B.update(((103,101,58),(102,101,59),(103,100,59)))
    check(len(B)==118)
    return B


def subprice(n,w):
    F=earlier.restore(106,w)
    total=comb(112-n,6)
    @lru_cache(None)
    def score(x):
        # Pri n=98 se tudi navaden stranski nivo lahko zmanjša na 22.
        # Odloča označeni nivo, v katerem je središče.
        a,b=(22,45) if x[0]<=22 else (40,36)
        u,r,s=a-x[0],b-x[1],b-x[2]
        check(min(u,r,s)>=0 and u+r+s==112-n)
        cnt=value=0
        for g in range(u+1):
            for h in range(r+1):
                k=6-g-h
                if k<0 or k>s:continue
                q=comb(u,g)*comb(r,h)*comb(s,k)
                cnt+=q
                value+=q*F((a-g,b-min(h,k),b-max(h,k)),0)
        check(cnt==total)
        return value
    return score,total


def double(data,bad):
    t,k,l,count,w,f=data
    t=tuple(t)
    check((t,k,l)==((102,98,62),'M','M') and len(f)==64)
    check(all(type(q)==int for q in w+f))
    fx,dx=subprice(102,f[:32])
    fy,dy=subprice(98,f[32:])
    cost,coefs,flag=v.params(t,k,l,w,[])
    check(not flag)
    X,Y,Z=v.full_rows(t,k,l)
    choose=sieve(Z,0,True)
    T=[[False]*113 for _ in range(113)]
    for p in P:
        if p in bad:continue
        for i,j,_ in permutations(p):T[i][j]=True
    num=0
    peak=None
    for sp in (0,1):
        ys=[(y,cost(1,y,sp,0)+dx*fy(y)) for y in Y]
        zs=[(z,cost(2,z,sp,0)) for z in Z]
        for x in X:
            if (x[0]<=22)!=sp:continue
            r,s,h=x
            cx=cost(0,x,sp,0)+dy*fx(x)
            d0,d1,d2=coefs(x,sp)
            for y,py in ys:
                alive=choose(x,y,sp)
                if not alive:continue
                p,q,j=y
                c0,c1,c2=d0*p+d1*j+d2*q,d0*j+d1*q+d2*p,d0*q+d1*p+d2*j
                base=cx+py
                rp,sq,rq,su,ru,sp0=r+p,s+q,r+q,s+j,r+j,s+p
                while alive:
                    bit=alive&-alive
                    alive-=bit
                    z,pz=zs[bit.bit_length()-1]
                    i,o,g=z
                    if not (T[rp+i][sq+o] and T[rq+g][su+i] and T[ru+o][sp0+g]):continue
                    val=base+pz+c0*i+c1*o+c2*g
                    num+=1
                    if val>=0:raise ValueError((t,x,y,z,val))
                    if peak is None or val>peak:peak=val
    check(count==num and num>0)
    print(t,k,l,'oba histograma, mrež',num,'maksimum',peak,flush=True)
    return num,peak


def verify():
    C=center262.verify()
    blocked=previous(C)
    T=[p for p in C if p not in blocked and p[0]>=102]
    check(len(T)==6 and all(102<=a<=103 and 97<=b<=100 for a,b,c in T))
    todo=set()
    for t in T:
        b=t[1]
        for k in ('M','B'):
            if b>=98:todo.add((t,k,'M'))
            if b>=99:todo.add((t,k,'B0'))
        todo.add((t,'B','D' if b>=98 else 'A'))
    data=json.loads((ROOT/'oba103.json').read_text('ascii'))
    raw=data['rows']
    todo.remove(((102,98,62),'M','M'))
    check(len(todo)==len(raw) and {(tuple(t),k,l) for t,k,l,fil,n,w,lev,j,f,u in raw
                                    if fil==2 and lev==0 and j is None}==todo)
    out=[earlier.branch(row,blocked) for row in raw]
    out.append(double(data['double'],blocked))
    print('Vej',len(out),'mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    print('Ob VRH104 ostane pri naslednjih profilih le X v M in Y v D oziroma pri 97 poljuben Y')
    print(T)


if __name__=='__main__':
    verify()
