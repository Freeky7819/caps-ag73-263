"""Izločitvi F in G kot prvih kritičnih profilov pri 264. Vhodi v NASLEDNJI.md."""
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import sys
import json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import sidro
from sidro import v,check
from zid import extend

def job(args):
    record,bad=args
    t,mode,raw,n,level,w=record
    a,b,c=t
    check(a==101 and b in (99,100) and sum(t)==264 and mode in ('D','B','M'))
    check(level in (1,2) and (b==100 or level==1))
    check(all(type(q)==int for q in w) and min(w[7:])>=0)
    check(len(w)==25+level+(1 if mode=='D' else 4))
    delta=int(mode=='B')
    @lru_cache(None)
    def first(x):
        r,s,d=v.m.sort(x)
        if s>41 or r>=43 and s>39:return None
        p=w[25]*(1-364*(r>=42))
        if level==2:p+=w[-1]*(3-364*sum(q>=41 for q in x))
        return p
    @lru_cache(None)
    def second(y):
        r,s,d=v.m.sort(y)
        if mode=='D':
            if s>41:return None
            return w[26]*(1-364*(r>=42)),False
        if mode=='M' and not v.m.fits6(y,'hill',False):return None
        if mode=='B' and (r,s,d) not in sidro.oneY(b):return None
        hi=r>40+delta
        p=w[26]*(364*(d<=22+delta)-56)+w[27]*(56-364*hi)
        return p,hi
    @lru_cache(None)
    def energy(x):return 2*sum(x)**2+54*sum(x),-364*v.m.vh(x)[0]
    seen=[0]
    def extension(t,mode0,rows):
        rows,f,g,k=extend(w[7:25]+[0,0])(t,mode0,rows)
        check(g==0)
        def price(X):
            seen[0]+=1
            x,y,z=X
            A,B=first(x),second(y)
            if A is None or B is None:return None
            p,hi=B
            if mode!='D':
                for i,u in ((28,x),(29,z)):
                    d,h=energy(u)
                    p+=w[i]*(d+hi*h)
            return p+A+f(X)
        return rows,price,g,k
    valid,hi=v.m.grids(tuple(t),('any',)*3,6,'base',w[:7],bad,{},
                       rule=v.rule102,extension=extension,prune_empty=True)
    check(valid==n and raw==seen[0] and n>0 and hi<0)
    return valid,hi

def verify(workers):
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    _,C=v.init(264)
    todo=[]
    for b in (100,99):
        t=(101,b,163-b)
        check(t in C)
        for mode in ('D','B','M'):
            row=data.pop(0)
            check(tuple(row[0])==t and row[1]==mode)
            todo.append((row,{p for p in C if p>t}))
    check(not data)
    out=[]
    with ProcessPoolExecutor(workers,initializer=v.m.regime,initargs=(False,True)) as pool:
        for (row,_),r in zip(todo,pool.map(job,todo),strict=True):
            print(tuple(row[0]),row[1],*r,flush=True)
            out.append(r)
    print('Vej',len(out),'mrež',sum(t[0] for t in out),'maksimum',max(t[1] for t in out))
    print('Ob NASLEDNJI prva kritična ni G. Če ima oddaljena 101 največ tri hiperravnine s 41+, prva ni F.')

if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
