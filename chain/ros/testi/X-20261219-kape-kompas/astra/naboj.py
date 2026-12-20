"""Spodnja meja za število oddaljenih 103-podkap pri 269. Glej ZID.md."""
import sys
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from functools import lru_cache
from itertools import groupby
from math import comb
sys.path.insert(0,str(Path(__file__).resolve().parent))
from meja import profiles,vh,check,grids,regime,fits6
from utezi import branches
from prisila import unusual


@lru_cache(None)
def rule(d,x,y):
    check(d==6)
    return [z for z in range(46) if x+y+z<104 or
            (x+y+z<=112 and fits6((x,y,z),'hill',False))]


def charge(a,b,c,d,e,f,g,h,i):
    l=a+b+c
    m=d+e+f
    r=g+h+i
    if (l>=103)+(m>=103)+(r>=103)>=2:return True
    if l==103:return unusual(a,b,c)
    if m==103:return unusual(d,e,f)
    if r==103:return unusual(g,h,i)
    return False


@lru_cache(None)
def ones():
    from histogrami import A,P,DOT
    from collections import Counter
    mats=[]
    for line in Path(__file__).with_name('razredi.txt').read_text('ascii').splitlines():
        n,y,k,*s=map(int,line.split())
        if n!=103:continue
        X=set(A)-set(s)|{y}
        h=Counter()
        for u in P:
            v=[0,0,0]
            for x in X:v[DOT[u][x]]+=1
            h[tuple(sorted(v,reverse=True))]+=1
        check(sum(h.values())==364)
        mats.append(h)
    check(len(mats)==18)
    return sorted(set().union(*mats)),mats


def run(args):
    p,mode,bad,lim,w,prices=args
    tab={}
    ext=None
    if mode=='one':
        labels,H=ones()
        check(len(prices)==len(labels) and all(type(v)==int for v in prices))
        f=dict(zip(labels,prices))
        check(all(sum(h[q]*f[q] for q in labels)<=0 for h in H))
        tab[103,'one']=f
        def ext(t,modes,rows):
            check(set(labels)<=set(rows[0]))
            rows[0]=labels
            return rows,None,0,0
    else:
        from zid import extend
        check(prices is None)
        ext=extend(w[-19:-1]+[0,0])
        w=w[:-19]+w[-1:]
    check(type(lim)==int and lim>=0 and type(w[-1])==int and w[-1]>=0)
    return grids(p,(mode,'any','any'),6,'del' if mode=='hill' else 'extra',
                 w[:-1],bad,tab,extension=ext,rule=rule,penalty=w[-1],limit=lim,charge=charge)


def verify(workers):
    data,dual=json.loads(Path(__file__).with_name('naboj.json').read_text(encoding='ascii'))
    n=sum(data[0][0])
    check(n==269)
    P=profiles(n,112)
    absent={p for p in P if p[1]>=104}
    for a,b,c in absent:
        check(224-a-b<=16 and c>27)
    large={p for p in P if p[0]>=104 and p[1]>=99 and p not in absent}
    allowed=[p for p in P if p not in absent|large]
    wanted={p for p in allowed if p[0]>=103 and p[1]>=99}
    counts=[]
    for (F,T),w in zip(branches(n,allowed),dual,strict=True):
        target=[1093,n*(2187-n)//2,n*(2187-n*n),*T]
        check(len(target)==len(w) and all(type(v)==int for v in w))
        for p,f in zip(allowed,F):
            check(sum(v*r for v,r in zip((1,*vh(p),*f),w))<=10**11*int(p in wanted))
        counts.append(-(-sum(v*r for v,r in zip(target,w))//10**11))
    left=large|{p for p in wanted if p[1]<103}
    jobs=[]
    for p,lines in groupby(data,lambda r:tuple(r[0])):
        left.remove(p)
        need={'hill','one'} if p[0]==103 else {'hill'}
        for _,mode,part in lines:
            lim,w=part[:2]
            need.remove(mode)
            jobs.append((p,mode,absent.copy(),lim,w,part[2] if mode=="one" else None))
        check(not need)
        if p[0]>103:absent.add(p)
    check(not left)
    with ProcessPoolExecutor(workers,initializer=regime,initargs=(False,True)) as pool:
        results=list(pool.map(run,jobs))
    print('Vej',len(results),'matrik',sum(a for a,b in results),'maksimum',max(b for a,b in results))
    k=min(min(counts),1+min(j[3] for j in jobs))
    print('Brez oddaljenega 104-reza je pri',n,'vsaj',k,'smeri z oddaljenim 103-rezom.')
    check(k>0)
    print('Ob P103 je a(7) <=',n-1)
    for size in (103,102,99):
        h=min(comb(104,size),k*comb(103,size))
        print(n,'oddaljenih',str(size)+'-podkap vsaj',h)
        print(n+1,'oddaljenih',str(size)+'-podkap vsaj',-(-(n+1)*h//(n+1-size)))
    return k


if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
