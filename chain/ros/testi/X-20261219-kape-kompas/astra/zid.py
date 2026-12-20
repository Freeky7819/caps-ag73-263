"""Izključitev velikosti 271 po dopolnitvi 105. Samo standardna knjižnica."""
import sys
import json
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from itertools import product
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import meja as m
from meja import sort, check, cen, vh, layer, profiles, grids, critical
from utezi import branches
from dopolni import layouts,coefficients
from face import dot

def read(name):
    return json.loads(Path(__file__).with_name(name+'.json').read_text(encoding='ascii'))

def types(n):
    if n>=105:return ('hill',)
    if n==104:return ('nc','hill')
    return ('any',)

def support():
    return [p for p in layer(6,104,'nc',True) if p!=(45,40,19)]

@lru_cache(None)
def rule(d,x,y):
    check(d==6)
    return [z for z in range(46) if x+y+z<=112 and
            any(m.fits6((x,y,z),k,True) for k in types(x+y+z))]


def extend(weights):
    def extension(t,modes,rows):
        for i,k in enumerate(modes):
            if k=='nc':
                check(t[i]==104)
                rows[i]=support()
        if not weights:return rows,None,0,0
        check(len(weights)==20 and all(type(w)==int and w>=0 for w in weights))
        terms=[u for u in product(range(3),repeat=3) if dot(u,t)==1]
        check(len(terms)==9)
        const=0
        triples=[]
        for u,p,q in zip(terms,weights[:18:2],weights[1:18:2]):
            i=(t[1]*u[1]-t[2]*u[2])%3
            const+=243*q-121*t[i]*(p-q)
            if p!=q:triples.append((*u,i,364*(p-q)))
        p,q=weights[-2:]
        const+=729*q-(364*sum(t)-cen(t))*(p-q)
        def bonus(X):
            x,y,z=X
            a,b,c=x[1]-x[2],y[1]-y[2],z[1]-z[2]
            s=0
            for i,j,k,r,w in triples:s+=w*X[r][(a*i+b*j+c*k)%3]
            return s
        return rows,bonus,364*(p-q),const
    return extension


def outer(t,previous,modes,kind,w,prices):
    extra=[]
    if kind.endswith('+'):
        w,extra=w[:-20],w[-20:]
        check(len(extra)==20)
        kind=kind[:-1]
    check(kind in ('base','del'))
    return grids(t,modes,6,kind,w,previous,prices,rule=rule,extension=extend(extra))


def compatible(X):
    x,y,z=X
    for r in range(3):
        q=[(x[i],y[(i+r)%3],z[(i-r)%3]) for i in range(3)]
        if max(map(sum,q))>=43 and any(sum(v)<43 and max(v)>=18 for v in q):return False
    return True


def inner(p,mode,allowed,w,f):
    a,b,c=p
    terms=[u for u in product(range(3),repeat=3) if dot(u,p)==1]
    count=0
    worst=None
    for X in layouts(p,mode,allowed):
        x,y,z=X
        if a>=43 and max(max(y),max(z))>=18:continue
        if not compatible(X):continue
        E,L=coefficients(p,mode,X,terms)
        if a in (43,44):
            E.append(121*cen(x)-40*a)
            if a==43:
                sp=min(x)<=9
                full=(18,18,9) if sp else (15,15,15)
                same=any(r-k==2 for r,k in zip(full,x))
                E.extend([121*(same and sp)-19,121*(same and not sp)-21])
        if not count:
            check(len(w)==len(E)+len(L) and all(type(v)==int for v in w))
            check(all(v>=0 for v in w[len(E):]))
        val=364*sum(r*k for r,k in zip(w,E+L))+f[p]
        for r in range(3):
            q=sort([x[i]+y[(i+r)%3]+z[(i-r)%3] for i in range(3)])
            val+=121*f[q]
        check(val<0,(p,mode,X,val))
        count+=1
        if worst is None or val>worst:worst=val
    check(count>0)
    return count,worst


def run(task):
    t,prev,modes,kind,w,detail=task
    m.regime(False)
    if w=='pair':
        check(modes[:2]==('hill','hill') and sum(t[:2])>=214 and t[2]>12)
        return 0,None,0,None
    prices={}
    n=0
    peak=None
    if detail:
        p,mode,available,packet=detail
        wo,wi,values=packet
        P=support()
        check(len(values)==len(P) and all(type(q)==int for q in values))
        f=dict(zip(P,values))
        n,peak=inner(p,mode,available,wi,f)
        prices[104,'nc']=f
        w=wo
        kind='base+'
    cnt,top=outer(t,prev,modes,kind,w,prices)
    return cnt,top,n,peak


def lift():
    blocks={(tuple(p),x,y):w for p,x,y,w in read('dvig')}
    P=support()
    available=set(P)
    for p in critical(104,45,6,P):
        check(p[1]<42)
        for mode in m.fullmode(p[0]):
            yield p,mode,available.copy(),blocks.pop((p,mode,''))
        available.remove(p)
    check(not blocks)


def verify(workers):
    data,tail=read('k270')
    n=sum(data[0][0])
    check(n==271)
    allp=set(profiles(n,112))
    previous=set()
    work=[]
    lifted=0
    for p,rows in data:
        t=tuple(p)
        check(t in allp and t not in previous)
        need=set(product(*(types(j) for j in t)))
        if t[0]==t[1]:need={u for u in need if u[0]<=u[1]}
        for modes,kind,w in rows:
            modes=tuple(modes)
            need.remove(modes)
            item=(t,previous.copy(),modes,kind,w)
            if kind=='lift':
                check(t==(104,103,64) and modes==('nc','any','any') and w is None)
                for detail in lift():
                    work.append((*item,detail))
                    lifted+=1
            else:work.append((*item,None))
        check(not need)
        previous.add(t)
    check(lifted>0)
    P=[p for p in profiles(n,112) if p not in previous]
    for (F,T),w in zip(branches(n,P),tail,strict=True):
        target=[1093,n*(2187-n)//2,n*(2187-n*n),*T]
        check(len(target)==len(w) and all(type(v)==int for v in w))
        check(sum(v*r for v,r in zip(target,w))>0)
        for p,f in zip(P,F):
            check(sum(v*r for v,r in zip((1,*vh(p),*f),w))<0)
    print('Konec',len(P),'profilov in',len(tail),'vej kvadratne forme',flush=True)
    results=[]
    with ProcessPoolExecutor(workers) as pool:
        for i,z in enumerate(pool.map(run,work),1):
            results.append(z)
            if i%25==0:print('Pregledanih vej',i,flush=True)
    print('Izključenih profilov',len(data),'vej',len(results),'od tega z notranjo ceno',lifted)
    for i,name in ((0,'Zunanje'),(2,'Notranje')):
        print(name,'matrike',sum(r[i] for r in results),'maksimum',max(r[i+1] for r in results if r[i+1] is not None))
    print('Ob vhodih v ZID.md je a(7) <=',n-1)
    return n-1

if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
