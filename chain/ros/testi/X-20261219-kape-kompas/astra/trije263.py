"""Celoštevilske cene s skupno izbiro X. Izračun pod pogoji v PRVIG263.md."""
from pathlib import Path
import sys
import json
from itertools import permutations, product
from math import comb
from functools import lru_cache

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import meja as m
from meja import check
from lega import options as marked
from nujni102 import oznake103

G=(101,99,63)
E=(101,101,61)
F=(101,100,62)
R=range(3)


@lru_cache(None)
def tables(a):
    if a==101:
        from sredina101 import enumerate101
        K,H,_=enumerate101()
        return K,H
    check(a in (102,103))
    tab=marked(a,True)
    K=sorted(set().union(*tab))
    return K,[[h.get(k,0) for k in K] for h in tab]


@lru_cache(None)
def outside(a):
    check(99<=a<=103)
    if a==103:return oznake103()
    if a==102:return {m.sort(p[1:]) for p in tables(102)[0]}
    return {m.sort(tuple(q[j]-int(j==i) for j in R)) for q in outside(a+1) for i in R}


def ordinary(a,x):
    r,s,t=m.sort(x)
    return (s<=41 and (a<101 or r<=42 or s<=39)
            and (a<102 or (r<=42 and s<=40)))


def rows(a,kind):
    if kind=='M':
        # Oba nivoja ob središču lahko zamenjamo s spremembo predznaka.
        return sorted({(x,y,z) for x in range(46) for y in range(46)
                       for z in [a-x-y] if 0<=z<=y and
                       ((x<=22 and y<=45) or (x<=40 and y<=36))})
    if kind=='B':
        check(101<=a<=103)
        return sorted({p[1:] for p in tables(a)[0]})
    if kind=='B0':return sorted(outside(a))
    if kind=='D':
        check(98<=a<=102)
        return [x for x in m.profiles(a,45) if ordinary(a,x)]
    check(kind=='A')
    return m.profiles(a,45)


def full_rows(t,k,l):
    a,b,c=t
    X=rows(a,k)
    if l in ('M','B'):
        Y=[q for i,j,h in rows(b,l) for q in ([(i,j,h),(i,h,j)] if j!=h else [(i,j,h)])]
    else:
        Y=[q for y in rows(b,l) for q in ([y,y[::-1]] if y[0]>y[1]>y[2] else [y])]
    Z=[p for u in m.profiles(c,45) for p in sorted(set(permutations(u)))]
    return X,Y,Z


@lru_cache(None)
def allowed(a,b,threshold):
    check(threshold in (102,103))
    return [c for c in range(46) if a+b+c<threshold or
            (a+b+c<=112 and m.fits6((a,b,c),'hill',False)) or
            (threshold<=a+b+c<=103 and m.sort((a,b,c)) in outside(a+b+c))]


def dot(w,v):
    return sum(a*b for a,b in zip(w,v,strict=True))


def params(t,k,l,w,hist):
    a,b,c=t
    xhill=k in ('M','B')
    extra=k=='B'
    d=112-a+extra
    sy=l in ('M','B','B0') and b>=99+2*(l!='M')
    check(all(type(q)==int for q in w+hist))
    cut=7+2*xhill+6*(k=='M')+2*sy
    check(all(q>=0 for q in w[cut:]))
    it=iter(w)
    def take(n):return [next(it) for _ in range(n)]
    base=take(7)
    special=take(2) if xhill else []
    deleted=take(6) if k=='M' else []
    special_y=take(2) if sy else []
    pair=take(2) if k=='M' else []
    lo,hi,p,q,ey,ez=take(6) if xhill else (0,)*6
    xd=take(int(a>=99)+int(a>=101)) if k=='D' else []
    yd=take(int(b>=99)+int(b>=101)) if l=='D' else []
    fx,fz=take(2) if sy else (0,0)
    check(next(it,None) is None)
    lookup={}
    if hist:
        check(k=='B')
        K,H=tables(a)
        check(len(K)==len(hist))
        low=min(dot(hist,r) for r in H)
        check(low>=0)
        print('  Skupni histogram, število in najnižja vsota',len(H),low,flush=True)
        lookup={key[1:]:u for key,u in zip(K,hist,strict=True)}
        check(len(lookup)==len(K))

    def oddcost(wt,n,x):
        if not wt:return 0
        y=[1-364*int(max(x)>=42)]
        if n>=101:y.append((2 if n==101 else 1)-364*sum(g>=41 for g in x))
        return dot(wt,y)

    def cost(j,x,sx,sj):
        n=t[j]
        V,H=m.vh(x)
        val=base[2*j]*(364*V-n*(729-n)//2)+base[2*j+1]*(364*H-n*(729-n*n))
        if j==0:
            val-=363*base[6]*a*b*c
            val+=oddcost(xd,n,x)
            if lookup:val+=lookup[x]
            if xhill:
                val+=dot(special,[364*sx-56,364*sx*(22-x[0])-11*d+20*extra])
                if k=='M':
                    cuts=[u-v for u,v in zip((22,45,45) if sx else (40,36,36),x)]
                    check(min(cuts)>=0 and sum(cuts)==d)
                    A=cuts[0]
                    B=sum(comb(z,2) for z in cuts)
                    C=sum(comb(z,3) for z in cuts)
                    g=364*comb(A,2)-40*comb(d,2)
                    val+=dot(deleted,[364*B-121*comb(d,2),364*C-40*comb(d,3),
                         364*A-121*d,9*(364*sx*B-20*comb(d,2))+g,
                         9*(364*sx*comb(A,2)-2*comb(d,2))-g,
                         3*(364*comb(A,3)-13*comb(d,3))-(d-2)*g])
                    val+=dot(pair,[g,81*(d//2)-g])
                val+=121*b*c*(hi-lo)+243*c*hi+56*b*c*(q-p)+243*d*c*p
        if j==1:
            val+=oddcost(yd,n,x)
            if sy:
                val+=dot(special_y,[364*sj-56,364*sj*(22-min(x))-11*(112-b+(l!='M'))+20*(l!='M')])
        if j!=0:val+=(ey if j==1 else ez)*(2*n*n+54*n-364*sx*V)
        if j!=1:val+=(fx if j==0 else fz)*(2*n*n+54*n-364*sj*V)
        return val

    def coefs(x,sx):
        v=[1092*base[6]*j for j in x]
        v[0]+=364*((lo-hi)+(27*sx-4)*(p-q))
        return v
    return cost,coefs,sy

def banned(t):
    N=sum(t)
    C=m.critical(N,112,7,m.profiles(N,112))
    check(t in C)
    return {p for p in C if p>t}


def branch(record,bad=None,hook=None):
    raw,k,l,threshold,size,w,*tail=record
    check(len(tail)<=1 and size>0)
    t=tuple(raw)
    if bad is None:bad=banned(t)
    cost,coefs,yflag=params(t,k,l,w,tail[0] if tail else [])
    X,Y,Z=full_rows(t,k,l)
    # Dovoljene prečne velikosti in preseki. En bit pomeni eno urejeno vrstico Z.
    T=[[False]*113 for _ in range(113)]
    for p in m.profiles(sum(t),112):
        if p in bad:continue
        for r,s,_ in permutations(p):T[r][s]=True
    bits=[[0]*46 for _ in R]
    for j,z in enumerate(Z):
        for i,v in enumerate(z):bits[i][v]|=1<<j
    mask=[[[sum(bits[j][v] for v in allowed(p,q,threshold))
              for q in range(46)] for p in range(46)] for j in R]
    f0,f1,f2=mask
    valid=0
    peak=None
    for sx in (0,1):
        xs=[x for x in X if int(k in ('M','B') and x[0]<=23)==sx]
        if not xs:continue
        ys=[(y,int(yflag and min(y)<=22+(l!='M'))) for y in Y]
        ys=[(y,sy,cost(1,y,sx,sy)) for y,sy in ys]
        zs=[[(z,cost(2,z,sx,sy)) for z in Z] for sy in range(2)]
        for x in xs:
            r,s,u=x
            cx=[cost(0,x,sx,sy) for sy in range(2)]
            d0,d1,d2=coefs(x,sx)
            for y,sy,py in ys:
                p,q,h=y
                # Pri z0 so prečne trojice (r,p,z0), (s,h,z0), (u,q,z0).
                v=(f0[r][p]&f0[s][h]&f0[u][q]&f1[r][h]&f1[s][q]&f1[u][p]&
                   f2[r][q]&f2[s][p]&f2[u][h])
                if not v:continue
                vv=zs[sy]
                c0,c1,c2=d0*p+d1*h+d2*q,d0*h+d1*q+d2*p,d0*q+d1*p+d2*h
                base=cx[sy]+py
                rp,sq,rq,sh,rh,sp=r+p,s+q,r+q,s+h,r+h,s+p
                while v:
                    bit=v&-v
                    v-=bit
                    z,pz=vv[bit.bit_length()-1]
                    a,b,c=z
                    if not (T[rp+a][sq+b] and T[rq+c][sh+a] and T[rh+b][sp+c]):continue
                    val=base+pz+c0*a+c1*b+c2*c
                    if hook is not None:
                        bonus=hook(x,y,z)
                        if bonus is None:continue
                        val+=bonus
                    valid+=1
                    if val>=0:raise ValueError((t,k,l,x,y,z,val))
                    if peak is None or val>peak:peak=val
    check(size==valid,(t,k,l,size,valid))
    print(t,k,l,threshold,'mrež',valid,'maksimum',peak,flush=True)
    return valid,peak


def near_G():
    data=json.loads((ROOT/'prviG263.json').read_text('ascii'))
    jobs=[(list(G),k,l,103) for k,l in product(('M','B'),('D','B0','M'))]
    check([tuple(row[:4]) for row in data]==jobs)
    out=[branch(row) for row in data]
    print('G z bližnjo 101, skupaj',sum(n for n,v in out),'maksimum',max(v for n,v in out))


if __name__=='__main__':
    near_G()
