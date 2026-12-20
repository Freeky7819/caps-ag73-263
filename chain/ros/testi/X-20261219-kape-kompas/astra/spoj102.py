"""Izključitev T in U. Skupni histogram ene 102-kape, glej SPOJ102.md."""
import sys
import json
from pathlib import Path
from itertools import product
from functools import lru_cache

HOME=Path(__file__).resolve().parent
sys.path.insert(0,str(HOME.parents[1]/'X-20261219-kape-pogledi'))
sys.path.insert(0,str(HOME))
from views import m,diagrams,make,panel,sorted3,R
from gosta103 import check,weighted,dot,generate,hist,faces,DELTA,Counter
from lega import options
from zid import extend

D=[p for p in m.profiles(102,42) if p[1]<=41 and (p[0]<42 or p[1]<=40)]
T=(102,102,63)
U=(102,101,64)

@lru_cache(None)
def one():
    return {m.sort(q[1:]) for h in options(102,True) for q in h}

@lru_cache(None)
def rule(d,x,y):
    check(d==6)
    def fits(z):
        n=x+y+z
        if n<102:return True
        p=m.sort((x,y,z))
        return n==102 and (p in D or p in one() or m.fits6(p,'hill',False))
    return [z for z in range(46) if fits(z)]

def crosscut(X):
    # Samo dva nevzporedna reza 42 in 41+. Stika 41/41 ne omejujemo.
    for i,j in product(R,repeat=2):
        if X[i][j]<15:continue
        sizes=[sum(X[i])]+[sum(X[h][(j+r*(h-i))%3] for h in R) for r in R]
        if max(sizes)==42 and sum(s>=41 for s in sizes)>=2:return True
    return False

def inner(p,mode,allowed,w,f):
    prices=[]
    for i,n in enumerate(p):
        if n<41:continue
        H=panel(n,mode if not i else '',-1)
        keys=sorted(set().union(*H))
        prices.append((i,H,keys))
    count=0
    peak=None
    for X,q in diagrams(p,mode,allowed):
        if crosscut(X):continue
        e,b=make(p,mode,X,q)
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
        check(value<0,(p,mode,X,value))
        peak=value if not count else max(peak,value)
        count+=1
    check(count>0)
    return count,peak

def outer(t,allowed,w,f):
    bad={q for q in m.profiles(267,112) if q>t}
    check(len(w)==(7 if t==T else 25))
    aff=[] if t==T else w[7:]+[0,0]
    def extension(t,mode,rows):
        rows[0]=allowed
        if t==T:rows[1]=allowed
        rows,points,g,k=extend(aff)(t,mode,rows)
        check(g==0)
        if f:
            def bonus(X):
                return f[m.sort(X[0])]+(points(X) if points else 0)
        else:bonus=points
        return rows,bonus,g,k
    n,h=m.grids(t,('any',)*3,6,'base',w[:7],bad,{},rule=rule,extension=extension)
    check(n>0 and h<0)
    return n,h

def verify():
    m.regime(False,True)
    check(len(D)==59 and generate()==hist())
    check(Counter(tuple(map(len,F)) for F in faces(DELTA))==m.DELTA)
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    total=[0,0]
    for t in (T,U):
        tt,rows,end=data.pop(0)
        check(tuple(tt)==t)
        allowed=D.copy()
        for p in ((41,41,20),(42,40,20)):
            for mode in m.fullmode(p[0]):
                pp,mm,extra,wo,wi,vals=rows.pop(0)
                check(tuple(pp)==p and mode==mm and extra is False)
                check(all(type(z)==int for z in wi+wo+vals))
                f=dict(zip(D,vals,strict=True))
                a,b=inner(p,mode,allowed,wi,f)
                n,h=outer(t,allowed,wo,f)
                total[0]+=a
                total[1]+=n
                print(t,p,mode,'notranje',a,b,'zunanje',n,h,flush=True)
            allowed.remove(p)
        check(not rows and all(type(z)==int for z in end))
        n,h=outer(t,allowed,end,{})
        total[1]+=n
        print(t,'zaključek',n,h,flush=True)
    check(not data)
    print('Matrik v 6D in 7D',*total)
    print('Ob vhodih v SPOJ102.md je a(7) <=',sum(T)-1)

if __name__=='__main__':verify()
