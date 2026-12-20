"""Odmev oddaljenosti iz TRI264 v F in G, ob pogojih v NASLEDNJI.md."""
from pathlib import Path
import sys
import json
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
import sidro
import prag101
from sidro import v,check,ista
from koren import Q,profiles

def pre(X,also101):
    x,y,z=X
    for j in range(3):
        q=[(x[i],y[(i+j)%3],z[(i-j)%3]) for i in range(3)]
        n=list(map(sum,q))
        hi,lo=max(n),min(n)
        if hi==102 and lo<=63:
            if any(not sidro.vrh265.allowed(*p) for p,r in zip(q,n) if r==102):return None
        if also101 and hi<=102 and lo<=62 and 101 in n:
            check(v.m.sort(n) in ((102,101,61),(101,101,62)))
            for p,r in zip(q,n):
                if r!=101:continue
                h,d,u=v.m.sort(p)
                if d>41 or h>=43 and d>39:return None
    return 0

def near(row,mode,bad):
    t,n0,n1,w,wx,f=row
    T=tuple(t)
    check(T[0]==101 and wx==[] and mode in ('D','B','M'))
    n=2*int(mode=='M')  # za Y z eno izjemo pri 99,100 ne določimo posebnih smeri
    ww=[0]*15+w[7:7+n]+[0]*8+w[31+n:]
    _,support,_,axis=sidro.matrix(T,mode,None,ww)
    core=w[:7]+w[7+n:25+n]+[0,0]+w[25+n:31+n]
    data=[t,'near','any','near',n0,core,f,'echo',n1,True]
    def guard(X):return support(X[1]) is not None and pre(X,False) is not None
    def add(X):
        price,sp=support(X[1])
        return price+axis(0,X[0],sp)+axis(2,X[2],sp)
    return v.calculate(data,bad,npoints=264,labels101=prag101.labels101,
                       echo=ista.echo,gridtest=guard,gridprice=add)

def job(args):
    a0,k,mode,extra,flags,row,bad=args
    t=tuple(row[0])
    check(t==a0)
    if t[1]==99 and k=='M' and mode in ('D','B'):
        check(not flags and not extra)
        return sidro.task(((t,mode,None,True,row),bad))
    if k=='B':
        check(not flags and not extra)
        return near(row,mode,bad)
    check(k=='M')
    n=2*flags.count(False)
    coeff=[]
    if n:row[3],coeff=row[3][:-n],row[3][-n:]
    check(all(type(q)==int and q>=0 for q in coeff))
    @lru_cache(None)
    def score(y,z):
        terms=[]
        for A,flag in zip((y,z),flags):
            zero=Q(A)==0
            if flag:
                if not zero:return None
            else:
                lo,hi=(40,202) if sum(A)%3 else (121,121)
                terms.extend((hi-364*zero,364*zero-lo))
        return sidro.dot(terms,coeff)
    def addition(X):
        if pre(X,extra) is None:return None
        return score(X[1],X[2])
    return sidro.task(((t,mode,None,True,row),bad),addition)

def verify(b,workers):
    check(b in (99,100))
    check(all(q[0]==364 or 40<=q[0]<=202 for q in profiles(6)))
    name='profilF' if b==100 else 'profilG'
    data=json.loads(Path(__file__).with_name(name+'.json').read_text('ascii'))
    _,C=v.init(264)
    bad={t for t in C if t[0]>102}
    t=(101,b,163-b)
    check(t in C and list(sidro.parts(t))==['D','B','M'])
    todo=[]
    for k in ('M','B'):
        for mode in sidro.parts(t):
            row=data.pop(0)
            check(row[:2]==[k,mode] and type(row[2])==bool)
            covered=set()
            for flags,w in row[3]:
                check(len(flags)<=2 and all(type(q)==bool for q in flags))
                covered.update(tuple(flags)+s for s in product((False,True),repeat=2-len(flags)))
                excl={q for q in C if q>t} if b==99 and k=='M' and mode in ('D','B') else bad
                todo.append((t,k,mode,row[2],flags,w,excl))
            check(len(covered)==4)
    check(not data)
    out=[]
    with ProcessPoolExecutor(workers,initializer=v.m.regime,initargs=(False,True)) as pool:
        for (_,k,mode,extra,flags,_,_),r in zip(todo,pool.map(job,todo),strict=True):
            print(t,k,mode,extra,flags,*r,flush=True)
            out.append(r)
    print('Vej',len(out),'mrež',sum(t[0] for t in out),'dvigov',sum(t[-2] for t in out),'maksimum',max(t[-1] for t in out))
    print('Ob TRI264 je pri', 'vsaki smeri' if b==100 else 'prvi kritični smeri',t,'sloj 101 oddaljen.')

if __name__=='__main__':verify(int(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 1)
