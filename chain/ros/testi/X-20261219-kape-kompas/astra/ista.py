"""Od dveh nasprotnih slik do dveh enako obrnjenih slik. Glej ISTA.md."""
import sys
import json
from pathlib import Path
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
from collections import Counter

sys.path.insert(0,str(Path(__file__).resolve().parent))
import prva266 as v
from meja import check
import stars

def multiplicities():
    sums=Counter(stars.A[x][y] for x in stars.P for y in stars.P)
    check(Counter(sums[t] for t in stars.V)=={1:45,10:198})
    check(all(sums[stars.A[x][x]]==1 for x in stars.P))
    print('Vsote iste 45-kape',sorted(Counter(sums.values()).items()),flush=True)

@lru_cache(None)
def cost(a,r,u):
    # Prečna premica z velikima a,r in malim u. Koliko točk je lahko zunaj M?
    n=a+r+u
    if n>=104 or (n>=98 and a>=42 and r>=42):return 0
    if n==103 or (n==102 and max(a,r)>=43):return 1
    if n==101 and max(a,r)>=43 and min(a,r)>=40:return 1
    return None

def echo(X,extra):
    x,y,z=X
    # Prva vrstica je urejena. Oba velika sloja sta 0,1. Preveri vsako povezavo.
    for i in (0,1):
        a,b=x[i],x[1-i]
        if a<37+extra:continue
        for A,B in ((y,z),(z,y)):
            for j,r in enumerate(A):
                if r<=23:continue
                u=B[(-i-j)%3]
                if u>23:continue
                e=cost(a,r,u)
                if e is None or a<37+extra+e:continue
                d=90-b-r+extra+e
                if d<=9 and B[(i-1-j)%3]>d:return False
    return True

def job(args):
    row,bad=args
    return v.calculate(row,bad,npoints=265,echo=echo)

def execute(todo,workers):
    out=[]
    with ProcessPoolExecutor(workers,initializer=v.m.regime,initargs=(False,True)) as pool:
        for (row,_),r in zip(todo,pool.map(job,todo),strict=True):
            print(tuple(row[0]),*row[1:4],row[7],*r,flush=True)
            out.append(r)
    print('Vej',len(out),'matrik po filtru',sum(t[0] for t in out),'dvigov prej',sum(t[1] for t in out),'potem',sum(t[2] for t in out),'maksimum',max(t[3] for t in out),flush=True)

def verify(workers):
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    multiplicities()
    N=265
    bad,C=v.init(N)
    P=v.m.profiles(N,112)
    bad.update(q for q in P if q[1]>=103)
    todo=[]
    for p in C:
        if p in bad or p[0]<=101:continue
        for k in v.modes(p):
            row=data.pop(0)
            check(tuple(row[0])==p and row[1]==k and row[2]=='any')
            check(row[7] in ('none','echo'))
            todo.append((row,bad.copy()))
        bad.add(p)
    check(not data)
    check([q for q in C if q[0]==102]==[(102,b,163-b) for b in (102,101,100,99)])
    execute(todo,workers)
    print('Ob vhodih v ISTA.md in po PRAG101 je v prvi kritični smeri vsaka 102 oddaljena, prvi sloj ima',102,'točki.')
    print('Ob dodatnem P102 bi sledilo a(7) <=',N-1)
if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
