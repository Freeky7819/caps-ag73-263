"""Ničle kvadratnih form in zadnji možnosti iz SIDRO."""
import json
from itertools import product
from pathlib import Path
import sys
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
import sidro
from sidro import v,check
from forma102 import profiles

@lru_cache(None)
def Q(x):
    a,b,c=x
    return (a*b+a*c+b*c)%3

def job(args):
    record,bad=args
    j,zero,wit=record
    t=tuple(wit[0])
    check(t==(104,98,62) and j in (2,4))
    check(len(zero)==2 and all(type(b)==bool for b in zero))
    n=2*zero.count(False)
    q=wit[3][-n:] if n else []
    if n:wit[3]=wit[3][:-n]
    check(all(type(a)==int and a>=0 for a in q))
    @lru_cache(None)
    def score(y,z):
        terms=[]
        for u,w in zip((y,z),zero,strict=True):
            c=Q(u)==0
            if w:
                if not c:return None
            else:terms.extend((202-364*c,364*c-40))
        return sidro.dot(terms,q)
    def additional(X):return score(X[1],X[2])
    return sidro.task(((t,'D',j,True,wit),bad),additional)

def verify(workers):
    pr=profiles(6)
    check([364,0,0] in pr and all(40<=p[0]<=202 for p in pr if p[0]!=364))
    print('Števila ničel kvadratne forme',sorted({p[0] for p in pr}),flush=True)
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    P=(104,98,62)
    bad,C=v.init(264)
    bad.update(p for p in C if p[1]>=103 or p>P)
    todo=[]
    for j in (2,4):
        for zero in product((False,True),repeat=2):
            row=data.pop(0)
            check(row[0]==j and tuple(row[1])==zero)
            todo.append((row,bad))
    check(not data)
    out=[]
    with ProcessPoolExecutor(workers,initializer=v.m.regime,initargs=(False,True)) as pool:
        for (row,_),r in zip(todo,pool.map(job,todo),strict=True):
            print(row[0],row[1],*r,flush=True)
            out.append(r)
    print('Vej',len(out),'mrež',sum(t[0] for t in out),'dvigov',sum(t[1] for t in out),'maksimum',max(t[2] for t in out),flush=True)
    print('Ob vhodih SIDRO je prva kritična smer pri 264 z največjim slojem velikosti največ',102)
if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
