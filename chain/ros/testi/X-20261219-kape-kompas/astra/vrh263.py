"""Izločitve pri 263 z 102 ali več v največjem sloju. Vhodi v VRH263.md."""
from pathlib import Path
import sys
import json
from functools import lru_cache
from itertools import permutations, product

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import trije263 as v
from trije263 import check,R,m
from sidro import marks,rank
from obE263 import points
from razmik import limits
import vrh265


def restore(a,prices):
    if not prices:return lambda x,i:0
    if a<106:return vrh265.restore(a,prices)
    check(a==106 and all(type(z)==int for z in prices))
    F=vrh265.v.vf(106,'hill','hist',prices)
    return lambda x,i:F[int(x[0]<=22),*x]


def sieve(Z,extra,axis,threshold=102):
    """Bit za vsako vrstico z. Upoštevamo obe vlogi vrstic v odboju."""
    bits=[[0]*46 for i in R]
    for j,z in enumerate(Z):
        for i,v0 in enumerate(z):bits[i][v0]|=1<<j
    prefix=[[sum(bb[:j+1]) for j in range(10)] for bb in bits]

    @lru_cache(None)
    def line(sp,i,a,other,p,h):
        # Prečna premica z velikostmi a=x_i, p=y_j, u=z_h.
        # Tudi ob neznanem preseku je dovoljen vsak u iz v.allowed.
        whole=0
        restrictions=[]
        for u in v.allowed(a,p,threshold):
            B=bits[h][u]
            if not B:continue
            n=a+p+u
            r,s,l=m.sort((a,p,u))
            fixed=n>=104 or (n>=98 and s>=42)
            known=fixed or n>=threshold or (n==102 and (r>=43 or s>=41)) or (n==101 and r>=43 and s>=40)
            if known:
                e=extra+int(not fixed)
                if axis:
                    if sp and i and l>23 and a>33+e:continue
                    if not sp and l<=23 and a>(33 if i else 25)+e:continue
                if sp and i and a>=37+e:
                    if p>23 and u<=23:
                        d=90-other-p+e
                        if d<=9:B&=prefix[(h-i)%3][d]
                    if u>23 and p<=23:
                        d=90-other-u+e
                        if d<=9:
                            restrictions.append((B,d))
                            continue
            whole|=B
        return whole,restrictions

    def choose(x,y,sp):
        alive=-1
        for i in R:
            other=x[3-i] if sp and i else 0
            for j in R:
                h=(-i-j)%3
                B,rest=line(sp,i,x[i],other,y[j],h)
                for C,d in rest:
                    if y[(i-h)%3]<=d:B|=C
                alive&=B
                if not alive:return 0
        return alive
    return choose


def ranks(t,w,j):
    check(t==(105,97,61))
    zero,nz=rank(j)
    ne=15+int(j==4)+len(nz)
    eq=w[15:ne]
    non=w[ne+8:]
    check(len(non)==2*(len(nz)+(j==4)) and all(type(c)==int for c in eq+non)
          and all(c>=0 for c in non))
    @lru_cache(None)
    def score(sp,r,s,d):
        h=(t[2]*s+t[1]*d)%3
        U=[r,h,(r+h)%3,(r-h)%3]
        if any(U[i] for i in zero):return None
        both=int(r==h==0)
        E=[364*both-40] if j==4 else []
        L=[]
        for i in nz:
            u=int(U[i]==0)
            E.append(364*u-121)
            L.extend((364*sp*u-11,20-364*sp*u))
        if j==4:L.extend((364*sp*both-2,8-364*sp*both))
        return v.dot(eq,E)+v.dot(non,L)
    return w[:15]+w[ne:ne+8],score


def branch(record,bad=None):
    raw,k,l,fil,size,w,lev,tag,f,u=record
    t=tuple(raw)
    check(fil in (1,2) and k in ('M','B') and size>0)
    if bad is None:bad=v.banned(t)
    w,affine=points(t,w,lev)
    check(not u or (not affine and k=='M'))
    add=marks(t,u or affine) if u or affine else None
    rankprice=None
    def ybonus(y):return 0
    if tag in ('far98','near98'):
        check((t,k,l)==((104,98,61),'M','D'))
        tail=w[23:]
        w=w[:23]
        check(all(type(q)==int and q>=0 for q in tail))
        if tag=='far98':
            check(len(tail)==1)
            def ybonus(y):return tail[0]*(1-364*int(max(y)>=42))
        else:
            check(len(tail)==2 and tail[0]==0)
            def ybonus(y):return tail[1]*(364*int(min(y)<=23)-56)
    elif tag is not None:
        check(k=='M' and l=='A')
        w,rankprice=ranks(t,w,tag)
    adjust=restore(t[0],f) if k=='M' else lambda x,i:0
    cost,coefs,yflag=v.params(t,k,l,w,f if k=='B' else [])
    X,Y,Z=v.full_rows(t,k,l)
    choose=sieve(Z,int(k=='B'),fil==2)
    T=[[False]*113 for _ in range(113)]
    for p in m.profiles(sum(t),112):
        if p in bad:continue
        for r,s,_ in permutations(p):T[r][s]=True
    valid=0
    peak=None
    for sx in (0,1):
        xs=[x for x in X if int(x[0]<=23)==sx]
        if not xs:continue
        ys=[(y,int(yflag and min(y)<=22+(l!='M'))) for y in Y]
        ys=[(y,sy,cost(1,y,sx,sy)+ybonus(y),(y[1]-y[2])%3) for y,sy in ys]
        zs=[[(z,cost(2,z,sx,sy),(z[1]-z[2])%3) for z in Z] for sy in range(2)]
        for x in xs:
            r,s,h=x
            dx=(s-h)%3
            cx=[cost(0,x,sx,sy)+adjust(x,0) for sy in range(2)]
            d0,d1,d2=coefs(x,sx)
            for y,sy,py,dy in ys:
                alive=choose(x,y,sx)
                if not alive:continue
                p,q,u0=y
                vv=zs[sy]
                c0,c1,c2=d0*p+d1*u0+d2*q,d0*u0+d1*q+d2*p,d0*q+d1*p+d2*u0
                base=cx[sy]+py
                rp,sq,rq,su,ru,sp=r+p,s+q,r+q,s+u0,r+u0,s+p
                while alive:
                    bit=alive&-alive
                    alive-=bit
                    z,pz,dz=vv[bit.bit_length()-1]
                    a,b,c=z
                    if not (T[rp+a][sq+b] and T[rq+c][su+a] and T[ru+b][sp+c]):continue
                    val=base+pz+c0*a+c1*b+c2*c
                    if rankprice:
                        bonus=rankprice(sx,dx,dy,dz)
                        if bonus is None:continue
                        val+=bonus
                    if add:val+=add(x,y,z,sx,0,dx,dy,dz)
                    valid+=1
                    if val>=0:raise ValueError((t,k,l,tag,x,y,z,val))
                    if peak is None or val>peak:peak=val
    check(size==valid,(t,k,l,tag,size,valid))
    print(t,k,l,tag,'mrež',valid,'maksimum',peak,flush=True)
    return valid,peak

def coverage(data):
    L=limits()
    def excluded(d,c):
        return d<=16 or (d in L and L[d]<c)
    C=m.critical(263,112,7,m.profiles(263,112))
    actual=[(tuple(t),k,l,tag) for t,k,l,_,_,_,_,tag,_,_ in data]
    todo=set(actual)
    check(len(actual)==len(todo))
    pair=0
    for t in C:
        a,b,c=t
        if a<102:continue
        if b>=102 and excluded(224-a-b+(a<104)+(b<104),c):
            pair+=1
            continue
        for k in (('M',) if a>=104 else ('M','B')):
            if (t,k,'A',None) in todo:
                todo.remove((t,k,'A',None))
                continue
            if t==(105,97,61):
                for j in range(-1,5):todo.remove((t,k,'A',j))
                continue
            check(98<=b<=103)
            for l in ('D','B0','M'):
                if b>=102 and l=='D':continue
                if b==98 and l=='B0':continue
                if l!='D' and excluded(224-a-b+(k=='B')+(l=='B0'),c):continue
                if t==(104,98,61) and l=='D':
                    for r in ('far98','near98'):todo.remove((t,k,l,r))
                else:todo.remove((t,k,l,None))
    check(not todo)
    left=[t for t in C if t[0]<102]
    print('Kritičnih',len(C),'od tega s parom bližnjih neposredno izločenih',pair,
          'za pregled',len(C)-pair-len(left),'profilov',len(data),'vej',flush=True)
    return left


def verify():
    data=json.loads((ROOT/'vrh263.json').read_text('ascii'))
    left=coverage(data)
    out=[branch(row) for row in data]
    print('Vej',len(data),'mrež',sum(n for n,v0 in out),'maksimum',max(v0 for n,v0 in out))
    print('Ob vhodih VRH263 ostanejo možne prve kritične smeri pri 263',left)
    print('Največji sloj v kritični smeri ima največ',max(t[0] for t in left))


if __name__=='__main__':
    verify()
