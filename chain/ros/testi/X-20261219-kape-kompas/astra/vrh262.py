"""Nujna prva smer pri 262 po spremembi z globalnim težiščem."""
import sys
import json
from pathlib import Path
from itertools import permutations, product
from functools import lru_cache
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from vrh263 import v,check,R,m,sieve,rank,marks,limits
from lega import options
import center262

PIVOT=(108,97,57)


@lru_cache(None)
def tables(a):
    rows=options(a)
    K=sorted(set().union(*rows))
    return K,[[h.get(q,0) for q in K] for h in rows]


def ranks(t,w,j):
    check(t==(108,97,57))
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


def forms(x,y,z,dy):
    # Ob oznaki 2 velja dz = -dx. Na jedru dx je tudi dz nič.
    r=(x[1]-x[2])%3
    d=(z[1]-z[2])%3
    check((r+d)%3==0)
    q=97-y[dy]
    for i,j,k in product(R,repeat=3):
        if i+j+k:yield 486-364*((i*r*r+j*q+k*d*d)%3)
    for row in (x,z):
        for u in (1,2):
            for j in R:
                yield 2+364*(r==0)*(4-3*((-u*row[0]+j*q)%3))


def one(t,l,tag,size,w,u,f,idx,bad):
    a=t[0]
    lookup={}
    valid_rows={0}
    if f:
        K,H=tables(a)
        check(all(type(q)==int for q in f) and len(f)==len(K))
        valid_rows={i for i,h in enumerate(H) if v.dot(f,h)>=0}
        lookup={q[1:]:v0 for q,v0 in zip(K,f,strict=True)}
        check(len(lookup)==len(K))
    def adjust(x):
        return lookup[x] if lookup else 0
    ext=[]
    qp=None
    if tag is not None:
        if tag==2 and len(w)==64:
            ext=w[26:]
            check(all(type(q)==int and q>=0 for q in ext))
            w=w[:26]
        w,qp=ranks(t,w,tag)
    add=marks(t,u) if u else None
    cost,coefs,flag=v.params(t,'M',l,w,[])
    check(not flag)
    X,Y,Z=v.full_rows(t,'M',l)
    choose=sieve(Z,0,True)
    T=[[False]*113 for _ in range(113)]
    for p in m.profiles(262,112):
        if p in bad:continue
        for r,s,_ in permutations(p):T[r][s]=True
    valid=0
    peak=None
    for sp in (0,1):
        xs=[x for x in X if int(x[0]<=22)==sp]
        ys=[(y,cost(1,y,sp,0),(y[1]-y[2])%3) for y in Y]
        zs=[(z,cost(2,z,sp,0),(z[1]-z[2])%3) for z in Z]
        for x in xs:
            r,s,h=x
            dx=(s-h)%3
            cx=cost(0,x,sp,0)+adjust(x)
            d0,d1,d2=coefs(x,sp)
            for y,py,dy in ys:
                alive=choose(x,y,sp)
                if not alive:continue
                p,q,j=y
                c0,c1,c2=d0*p+d1*j+d2*q,d0*j+d1*q+d2*p,d0*q+d1*p+d2*j
                base=cx+py
                rp,sq,rq,su,ru,sp0=r+p,s+q,r+q,s+j,r+j,s+p
                while alive:
                    bit=alive&-alive
                    alive-=bit
                    z,pz,dz=zs[bit.bit_length()-1]
                    l0,p0,g=z
                    if not (T[rp+l0][sq+p0] and T[rq+g][su+l0] and T[ru+p0][sp0+g]):continue
                    val=base+pz+c0*l0+c1*p0+c2*g
                    if qp:
                        bonus=qp(sp,dx,dy,dz)
                        if bonus is None:continue
                        val+=bonus
                    if add:val+=add(x,y,z,sp,0,dx,dy,dz)
                    if ext:val+=v.dot(ext,forms(x,y,z,dy))
                    valid+=1
                    if val>=0:raise ValueError((t,l,tag,x,y,z,val))
                    if peak is None or val>peak:peak=val
    check(size==valid,(t,l,tag,size,valid))
    print(t,l,tag,'cena',idx,'mrež',valid,'maksimum',peak,flush=True)
    return valid_rows,peak


def group(row,C):
    raw,l,tag,size,plans=row
    t=tuple(raw)
    check(size>0 and plans)
    if any(f for w,u,f in plans):
        check(all(f for w,u,f in plans))
        wanted=set(range(len(tables(t[0])[1])))
    else:wanted={0}
    seen=set()
    peaks=[]
    bad={q for q in C if q>t}
    for i,(w,u,f) in enumerate(plans):
        ids,top=one(t,l,tag,size,w,u,f,i,bad)
        seen.update(ids)
        peaks.append(top)
        if len(plans)>1:
            print('  Pokritih histogramov',len(ids),'doslej skupaj',len(seen),'od',len(wanted),flush=True)
    check(seen==wanted,(t,tag,'manjka',wanted-seen))
    return size,len(plans),max(peaks)


def quadbound(n):
    # Diagonalni koeficienti nad F3, tudi ničelni.
    def mass(cs):
        p=[1,0,0]
        for c in cs:p=[p[i]+2*p[(i-c)%3] for i in R]
        check(sum(p)==3**n and p[1]%2==0 and p[2]%2==0)
        return p[1]//2+p[2]
    return max(map(mass,product(R,repeat=n)))


def verify():
    check(quadbound(6)==486 and quadbound(5)==162)
    C=center262.verify()
    data=json.loads((ROOT/'vrh262.json').read_text('ascii'))
    jobs={(tuple(t),l,j) for t,l,j,_,_ in data}
    check(len(data)==len(jobs))
    todo=jobs.copy()
    L=limits()
    def pair(b,c,d):
        return c>27 and (d<=16 or (d in L and L[d]<c))
    for t in C:
        a,b,c=t
        if a<108:continue
        check(t>=PIVOT)
        if t==PIVOT:
            for j in range(-1,5):todo.remove((t,'A',j))
        elif (t,'A',None) in todo:todo.remove((t,'A',None))
        else:
            check(b>=98 and pair(b,c,224-a-b+(99<=b<104)))
            if b<102:todo.remove((t,'D',None))
    check(not todo)
    res=[group(row,C) for row in data]
    print('Izločenih prvih profilov',sum(t[0]>=108 for t in C),'vej',len(data),
          'cen',sum(k for n,k,h in res),'mrež po vejah',sum(n for n,k,h in res),
          'ocen',sum(n*k for n,k,h in res),'maksimum',max(h for n,k,h in res))
    print('Največji sloj v smeri z novega seznama ima največ',max(t[0] for t in C if t[0]<108))


if __name__=='__main__':
    verify()
