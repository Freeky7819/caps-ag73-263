"""Spremljaj isto zunanjo točko v vseh 364 smereh. Vhodi v IZJEMA263.md."""
from pathlib import Path
from math import comb
from itertools import permutations
import sys
import json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import lega as lg
from blizu import generate
import trije263 as v
from trije263 import check,m,R


def profiles(a):
    # Podpora označenih profilov 103, vključno z obema predznakoma normale.
    rows=generate()
    check(rows==(ROOT/'razredi.txt').read_text('ascii'))
    data=set()
    for line in rows.splitlines():
        n,y,_,*S=map(int,line.split())
        if n!=103:continue
        for u,B in zip(lg.P,lg.facts(),strict=True):
            x=list(B)
            h=lg.DOT[u][y]
            for i in S:x[lg.DOT[u][i]]-=1
            x[h]+=1
            data.add((*x,h))
            data.add((x[0],x[2],x[1],(-h)%3))
    for n in range(103,a,-1):
        fresh=set()
        for p,q,r,h in data:
            for j in R:
                x=tuple(b-int(i==j) for i,b in enumerate((p,q,r)))
                if min(x)>=0 and x[h]>=1:fresh.add((*x,h))
        data=fresh
    out={}
    for p,q,r,h in sorted(data):
        if q<r or (q==r and h==2):continue
        check(h in R and p+q+r==a)
        out.setdefault((p,q,r),[]).append(h)
    return out


def extra(a,x,h):
    s=int(x[0]<=23)
    D=[c-u+int(i==h) for i,(c,u) in enumerate(zip((22,45,45) if s else (40,36,36),x))]
    d=113-a
    check(min(D)>=0 and sum(D)==d)
    p=D[0]
    pairs=sum(comb(i,2) for i in D)
    tri=sum(comb(i,3) for i in D)
    g=364*comb(p,2)-40*comb(d,2)
    return [364*(h==0)-121,364*s*(h==0)-20,
            364*pairs-121*comb(d,2),364*tri-40*comb(d,3),
            364*p-121*d,9*(364*s*pairs-20*comb(d,2))+g,
            9*(364*s*comb(p,2)-2*comb(d,2))-g,
            3*(364*comb(p,3)-13*comb(d,3))-(d-2)*g,
            g,81*(d//2)-g]


def branch(row):
    t,th,count,lifts,w=row
    t=tuple(t)
    check(th==(103 if t[0]==100 else 102))
    check(all(type(q)==int for q in w) and len(w)==27 and min(w[17:])>=0)
    cost,coefs,sy=v.params(t,'B','D',w[:9]+w[19:],[])
    check(not sy)
    a,b,c=t
    X=profiles(a)
    _,Y,Z=v.full_rows(t,'A','D')
    bad=v.banned(v.E)
    T=[[False]*113 for _ in range(113)]
    for p in m.profiles(263,112):
        if p in bad:continue
        for i,j,_ in permutations(p):T[i][j]=True
    bits=[[0]*46 for i in R]
    for j,z in enumerate(Z):
        for i,r in enumerate(z):bits[i][r]|=1<<j
    masks=[[[sum(bits[h][q] for q in v.allowed(i,j,th))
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
            # Ostali členi so neodvisni od h, zato je dovolj maksimum.
            cx=cost(0,x,sp,0)+max(v.dot(w[9:19],extra(a,x,h)) for h in hs)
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
                    l,g,f=z
                    if not (T[rp+l][sq+g] and T[rq+f][sh+l] and T[rh+g][sp0+f]):continue
                    val=base+pz+c0*l+c1*g+c2*f
                    num+=1
                    cnt+=len(hs)
                    if val>=0:raise ValueError((t,x,hs,y,z,val))
                    if peak is None or val>peak:peak=val
    check(num==count and cnt==lifts and num>0,(num,count,cnt,lifts))
    print(t,'mrež',num,'dvigov',cnt,'maksimum',peak,flush=True)
    return num,cnt,peak


def verify():
    data=json.loads((ROOT/'izjema263.json').read_text('ascii'))
    check([tuple(r[0]) for r in data]==[(100,101,62),(99,101,63)])
    out=[branch(row) for row in data]
    print('Mrež',sum(q[0] for q in out),'dvigov',sum(q[1] for q in out),'maksimum',max(q[2] for q in out))
    print('Ob OBE263 pri prvi E ostane v F in G samo D/D.')


if __name__=='__main__':
    verify()
