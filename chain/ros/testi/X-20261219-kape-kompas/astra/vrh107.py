"""Izločitev prve kritične smeri z vrhom 107 pri 262. Glej VRH107.md."""
from pathlib import Path
import sys
import json
from itertools import permutations, product
from functools import lru_cache

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

import vrh263 as earlier
from vrh263 import v,check,R,m,sieve,rank,marks,limits
from vrh262 import tables,quadbound
import center262

P=m.profiles(262,112)


def gap(d,c):
    return c>27 and (d<=16 or (d in limits() and limits()[d]<c))


def pair(p):
    a,b,c=p
    return b>=102 and gap(224-a-b+(a<104)+(b<104),c)


def ranks(t,w,j):
    check(t[0] in (102,103,104,105,106,107) and t[1] in range(95,102))
    start=8+int(t[1]>=99)+int(t[1]>=101)
    zero,nz=rank(j)
    ne=15+int(j==4)+len(nz)
    eq=w[15:ne]
    non=w[ne+start:]
    check(len(non)==2*(len(nz)+(j==4)) and all(type(c)==int for c in eq+non)
          and all(c>=0 for c in non))
    @lru_cache(None)
    def score(sp,r,s,d):
        h=(t[2]*s+t[1]*d)%3 if t[1]%3 or t[2]%3 else s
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
    return w[:15]+w[ne:ne+start],score



def form_price(t,tag,ext):
    # Raje izračunamo vsako od največ 3^6 vrednosti samo enkrat.
    @lru_cache(None)
    def score(dx,dy,dz,vx,vy,vz):
        G=[]
        short=[]
        for i,(n,h,q) in enumerate(zip(t,(dx,dy,dz),(vx,vy,vz))):
            if n%3:
                G.append(q)
            elif ((i==0 and tag in (-1,0)) or (i==1 and tag in (-1,1))
                  or (i==2 and t[1]%3 and tag in (-1,1))):
                check(h==0)
                G.append(q)
            else:
                G.append(h*h%3)
                short.append((i,h,q))
        vals=[]
        for a,b,c in product(R,repeat=3):
            if a+b+c:vals.append(486-364*((a*G[0]+b*G[1]+c*G[2])%3))
        for i,h,q in short:
            # Ko sta X in še ena vrstica deljivi s tri in sta odčitka
            # sorazmerna, oba kvadrata na tem jedru izgineta.
            omit={i}
            if tag in (2,3) and t[0]%3==0:
                omit.update(j for j,_,_ in short)
            A=[G[j] for j in R if j not in omit]
            for u in (1,2):
                for w in product(R,repeat=len(A)):
                    vals.append(2+364*(h==0)*(4-3*((u*q+v.dot(w,A))%3)))
        return v.dot(ext,vals)
    a,b,c=t
    def add(x,y,z,r,s,d):
        return score(r,s,d,(a-x[a*r%3])%3,(b-y[b*s%3])%3,(c-z[c*d%3])%3)
    return add


def price(row,bad):
    raw,l,tag,mode,size,w,u,f,ext=row
    t=tuple(raw)
    a,b,c=t
    check(a in (102,103,104,105,106,107) and l==('D' if b>=98 else 'A'))
    check(mode in ('all','far','near') and (mode=='all' or b==98))
    yz=0
    if mode=='far':
        yz=w[-1]
        w=w[:-1]
        check(type(yz)==int and yz>=0)
    check(size>0 and all(type(q)==int and q>=0 for q in ext))
    if ext:
        check((a,b,tag) in ((107,98,1),(107,97,0),(107,97,4)) or
              (a==106 and b in (97,98)) or (a in (104,105) and b<=99)
              or (a,b) in ((103,98),(102,99),(103,97),(102,98),(104,96),(105,95),(104,95)))
    bonus_form=form_price(t,tag,ext) if ext else None
    w,qp=ranks(t,w,tag)
    add=marks(t,u) if u else None
    if a==107:
        K,H=tables(a)
        check(all(type(q)==int for q in f) and len(f)==len(K))
        check(min(v.dot(f,h) for h in H)>=0)
        lookup={key[1:]:s for key,s in zip(K,f,strict=True)}
        check(len(lookup)==len(K))
        adjust=lambda x:lookup[x]
    else:
        F=earlier.restore(a,f)
        adjust=lambda x:F(x,0)
    cost,coefs,flag=v.params(t,'M',l,w,[])
    check(not flag)
    X,Y,Z=v.full_rows(t,'M',l)
    if mode=='near':Y=[y for y in Y if max(y)<=42 or min(y)<=23]
    choose=sieve(Z,0,True)
    T=[[False]*113 for _ in range(113)]
    for p in m.profiles(262,112):
        if p in bad:continue
        for r,s,_ in permutations(p):T[r][s]=True
    valid=0
    peak=None
    for sp in (0,1):
        xs=[x for x in X if int(x[0]<=22)==sp]
        ys=[(y,cost(1,y,sp,0)+yz*(1-364*(max(y)>=42)),(y[1]-y[2])%3) for y in Y]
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
                    if tag is not None:
                        bonus=qp(sp,dx,dy,dz)
                        if bonus is None:continue
                        val+=bonus
                    if add:val+=add(x,y,z,sp,0,dx,dy,dz)
                    if bonus_form:val+=bonus_form(x,y,z,dx,dy,dz)
                    valid+=1
                    if val>=0:raise ValueError((t,l,tag,x,y,z,val))
                    if peak is None or val>peak:peak=val
    check(size==valid,(t,l,tag,size,valid))
    print(t,l,tag,mode,'mrež',valid,'maksimum',peak,flush=True)
    return valid,peak


def verify():
    C=center262.verify()
    check(quadbound(6)==486)
    data=json.loads((ROOT/'vrh107.json').read_text('ascii'))
    raw=data['aux']
    t0=(107,97,58)
    inner=(103,103,56)
    check(tuple(raw[0])==inner and raw[1:4]==['B','B0',2] and raw[6:8]==[0,None])
    check(gap(224-103-103+1,56))
    bad0={p for p in C if p>t0}
    extra={p for p in P if pair(p)}
    check(len(extra-bad0)==12 and inner not in extra|bad0)
    print('Samodejno odstranjeni nekritični pari',len(extra-bad0))
    aux=earlier.branch(raw,bad0|extra)
    expect=set()
    for t in C:
        a,b,c=t
        if a!=107:continue
        if b>=102:
            check(pair(t))
            continue
        check(97<=b<=101 and (b==97 or gap(224-a-b+(b>=99),c)))
        for tag in ([None] if b>=100 else range(-1,5)):
            for mode in (('near','far') if b==98 and tag==-1 else ('all',)):
                expect.add((t,tag,mode))
    prices=data['prices']
    check(len(prices)==len(expect) and {(tuple(r[0]),r[2],r[3]) for r in prices}==expect)
    out=[]
    for row in prices:
        t=tuple(row[0])
        bad={p for p in C if p>t}
        if t==t0 and row[2] in (0,4):
            bad|=extra
            if row[2]==0:bad.add(inner)
        out.append(price(row,bad))
    print('Pri vrhu 107 profilov',sum(t[0]==107 for t in C),'cen',len(prices),
          'mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    print('Skupaj s pomožno vejo',len(out)+1,'mrež',sum(n for n,pk in out)+aux[0],
          'maksimum',max(pk for n,pk in out+[aux]))
    print('Ob VRH262 ostane možnosti za prvo smer',sum(p[0]<107 for p in C),
          'največji še možni prvi člen',max(p[0] for p in C if p[0]<107))


if __name__=='__main__':
    verify()
