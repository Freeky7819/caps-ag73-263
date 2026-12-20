"""Prehod od dopolnitve pri 104 do 7D. Samo celoštevilska preverba."""
from pathlib import Path
import sys
import json
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
import meja as m
from meja import check
from naboj import rule
from razmik import limits

def odd(p):
    a,b,c=p
    return b<=41 and (a<=42 or b<=40)

def cases(t):
    a,b,c=t
    if b>=104:return []
    y='odd' if b==103 else 'any'
    if a>=104:return [('hill',y,'any')]
    if a==103:return [(k,y,'any') for k in ('hill','one','odd')]
    return [('any','any','any')]

def init(n):
    P=m.profiles(n,112)
    C=m.critical(n,112,7,P)
    gap=limits()
    for a,b,c in P:
        if b>=103:
            d=224-a-b+int(a==103)+int(b==103)
            check(0<=d<=20 and (27 if d<=16 else gap[d])<c)
    print(n,'profilov',len(P),'kritičnih',len(C),'z b ≥ 104 odpade',sum(b>=104 for a,b,c in P),flush=True)
    return {p for p in P if p[1]>=104},C

def tables(t,modes):
    def extension(t,substitutes,rows):
        for i,k in enumerate(modes):
            if k=='odd':
                check(t[i]==103)
                rows[i]=[p for p in rows[i] if odd(p)]
            if k=='one':
                check(t[i]==103)
                check(k==substitutes[i])
        return rows,None,0,0
    return extension

def base(task):
    t,modes,bad,count,w=task
    simple=tuple('any' if k=='odd' else k for k in modes)
    n,h=m.grids(t,simple,6,'base',w,bad,{},rule=rule,extension=tables(t,modes))
    check(n==count and n>0 and h<0,(t,modes,n,count,h))
    return n,h

def run(workers):
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    N=270
    bad,C=init(N)
    tasks=[]
    for p in C:
        for modes in cases(p):
            t,k,n,w=data.pop(0)
            check((tuple(t),tuple(k))==(p,modes))
            tasks.append((p,modes,bad.copy(),n,w))
        bad.add(p)
    check(not data)
    with ProcessPoolExecutor(workers,initializer=m.regime,initargs=(False,True)) as pool:
        out=list(pool.map(base,tasks))
    for (p,k,_,_,_),(n,h) in zip(tasks,out):
        print(p,k,n,h)
    print('Vej',len(tasks),'matrik',sum(n for n,h in out),'največja leva stran',max(h for n,h in out))
    print('Ob vhodih v PREHOD.md je a(7) <=',N-1)
if __name__=='__main__':run(int(sys.argv[1]) if len(sys.argv)>1 else 1)
