"""Pri 266 preveri tri preostale profile. Vhodi v DVOJNISPOJ.md."""
import sys
import json
from pathlib import Path
from itertools import product

HOME=Path(__file__).resolve().parent
sys.path.insert(0,str(HOME.parents[1]/'X-20261219-kape-pogledi'))
sys.path.insert(0,str(HOME))
from spoj102 import (D, m, diagrams, make, panel, sorted3, crosscut,
                     weighted, dot, check, generate, hist, faces, DELTA,
                     Counter, one, rule, extend)
from marks42 import bc_extra

T=(102,102,62)
U=(102,101,63)
V=(102,100,64)
Y=[p for p in m.profiles(101,45) if p[1]<=41 and (p[0]<43 or p[1]<=40)]
P=(41,41,20)
Q=(41,40,21)
FIRST=[(42,40,20),(42,39,21)]
CRIT=m.critical(102,42,6,D)

def inner(p,kind,extra,allowed,w,f):
    prices=[]
    for i,n in enumerate(p):
        if n<41:continue
        H=panel(n,kind if not i else '',-1)
        keys=sorted(set().union(*H))
        prices.append((i,H,keys))
    count=0
    peak=None
    for X,q in diagrams(p,kind,allowed):
        if crosscut(X):continue
        e,b=make(p,kind,X,q)
        if extra:
            check(kind=='')
            b=b+bc_extra(p,X,kind)
        if count==0:
            pos=len(e)+len(b)
            c=w[:pos]
            weighted(c,e,b)
            tags=[]
            for i,H,keys in prices:
                tab=dict(zip(keys,w[pos:pos+len(keys)],strict=True))
                check(all(sum(h[k]*tab[k] for k in h)>=0 for h in H))
                tags.append((i,tab))
                pos+=len(keys)
            check(pos==len(w))
        cost=dot(e+b,c)+121*sum(v[sorted3(X[i])] for i,v in tags)
        value=364*cost-f[p]-121*sum(f[r] for r in q)
        check(value<0,(p,kind,X,value))
        peak=value if not count else max(peak,value)
        count+=1
    check(count>0)
    return count,peak

def outer(t,first,second,w,prices):
    # T ima dve oddaljeni 102, U oddaljeni 102 in 101, V samo oddaljeno 102.
    bad={q for q in m.profiles(266,112) if q>t}
    check(len(w)==(28 if t==V else 29))
    check(all(type(z)==int for z in w) and min(w[7:])>=0)
    def ext(t,mode,rows):
        rows[0]=first
        if t==T:rows[1]=second
        if t==U:rows[1]=Y
        rows,points,g,k=extend(w[7:27])(t,mode,rows)
        a,b=w[27],w[28] if t!=V else 0
        def bonus(X):
            v=points(X)
            if a:v+=a*(1-364*(max(X[0])>=42))
            if b:v+=b*(1-364*(max(X[1])>=42))
            if prices:
                v+=prices[0][m.sort(X[0])]
                if len(prices)==2:v+=prices[1][m.sort(X[1])]
            return v
        return rows,bonus,g,k
    n,h=m.grids(t,('any',)*3,6,'base',w[:7],bad,{},rule=rule,extension=ext)
    check(n>0 and h<0)
    return n,h

def near101(data):
    # Zamenjamo prva dva sloja. Leksikografske prepovedi ostanejo za urejeni U.
    t=(101,102,63)
    bad={q for q in m.profiles(266,112) if q>U}
    support=sorted({m.sort(tuple(a[j]-int(j==i) for j in range(3)))
                    for a in one() for i in range(3)},reverse=True)
    total=0
    for k,target in (('hill','base'),('near101','rich')):
        kind,level,n,w=data.pop(0)
        check(kind==k and level==target and all(type(i)==int for i in w))
        check(len(w)==(29 if k=='hill' else 31) and min(w[9:])>=0)
        def ext(t,mode,rows):
            rows[1]=D.copy()
            rows,points,g,c=extend(w[9:29])(t,mode,rows)
            if k=='hill':return rows,points,g,c
            rows[0]=support
            l,r=w[7:9]
            ey,ez=w[29:]
            c+=ey*(2*102**2+54*102)+ez*(2*63**2+54*63)
            def bonus(X):
                x,y,z=X
                sp=min(x)<=23
                v=points(X)+l*(364*sp-56)+r*(364*sp*(22-min(x))-(11*12-20))
                if sp:v-=364*(ey*m.vh(y)[0]+ez*m.vh(z)[0])
                return v
            return rows,bonus,g,c
        mode=('hill' if k=='hill' else 'any','any','any')
        w0=w[:9] if k=='hill' else w[:7]
        size,h=m.grids(t,mode,6,'base',w0,bad,{},rule=rule,extension=ext)
        check(size==n and size>0 and h<0)
        print(U,k,size,h,flush=True)
        total+=size
    check(not data)
    return total

def run():
    m.regime(False,True)
    check(len(D)==59 and generate()==hist())
    check(Counter(tuple(map(len,F)) for F in faces(DELTA))==m.DELTA)
    check(CRIT[:2]==FIRST and CRIT[2:]==[P,Q,(41,39,22),(40,40,22),(40,39,23)])
    aux,data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    outsum=near101(aux)
    insum=0
    for t in (T,U,V):
        tt,rows,end=data.pop(0)
        check(tuple(tt)==t)
        allowed=D.copy()
        for p in (FIRST+[P,Q] if t==T else [P]):
            for kind in m.fullmode(p[0]):
                allowed2=allowed.copy()
                multi=t==T and p==P
                # Pri dveh histogramih je q prva prisotna kritična smer drugega reza.
                for q in ([q for q in CRIT if q in allowed] if multi else [None]):
                    pp,kk,extra,qq,wo,tabs=rows.pop(0)
                    check(tuple(pp)==p and kk==kind and extra is (t==T and p[0]==41))
                    check((q is None and qq is None) or (q is not None and tuple(qq)==q))
                    check(len(tabs)==1+int(multi))
                    prices=[]
                    stats=[]
                    for i,(w,values) in enumerate(tabs):
                        check(all(type(a)==int for a in w+values))
                        f=dict(zip(D,values,strict=True))
                        prices.append(f)
                        support=allowed2 if i else allowed
                        if p[0]==42:support=[r for r in support if r[0]<42]
                        a,b=inner(q if i else p,'' if i else kind,extra,support,w,f)
                        stats.append((a,b))
                        insum+=a
                    n,h=outer(t,allowed,allowed2,wo,prices)
                    outsum+=n
                    print(t,p,kind,q,'notranje',*stats,'zunanje',n,h,flush=True)
                    if multi:allowed2.remove(q)
                if multi:check(not set(CRIT).intersection(allowed2))
            allowed.remove(p)
        check(not rows)
        n,h=outer(t,allowed,allowed,end,[])
        outsum+=n
        print(t,'zaključek',n,h,flush=True)
    check(not data)
    print('Matrik v 6D in 7D',insum,outsum)
    print('Ob vhodih v DVOJNISPOJ.md je a(7) <=',sum(T)-1)

if __name__=='__main__':run()
