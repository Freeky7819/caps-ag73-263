"""Od N=265 do oddaljene 101-podkape brez P103. Vhodi v NUJNI101.md."""
from pathlib import Path
import sys
import json
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache

sys.path.insert(0,str(Path(__file__).resolve().parent))
import prva266 as v
from meja import check
import prag101

@lru_cache(None)
def one101():
    return {v.m.sort(tuple(r[j]-int(j==i) for j in range(3))) for r in v.one() for i in range(3)}

@lru_cache(None)
def cut(d,x,y):
    # Brez oddaljene 101 se seznam bližnjih profilov od 101 naprej skrajša.
    def ok(z):
        n=x+y+z
        if n not in (101,102):return True
        p=v.m.sort((x,y,z))
        return v.m.fits6(p,'hill',False) or p in (v.one() if n==102 else one101())
    return [z for z in v.rule(d,x,y) if ok(z)]

def job(args):
    row,bad=args
    return v.calculate(row,bad,npoints=265,precut=cut)

def verify(workers):
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    N=265
    bad,C=v.init(N)
    P=v.m.profiles(N,112)
    bad.update(q for q in P if q[1]>=103)
    G=set()
    for p in C:
        a,b,c=p
        if a<104 or b not in (101,102):continue
        d=225-a-b
        if d<=16 or d<=21 and v.gaps()[d]<c:G.add(p)
    check(len(G)==18)
    todo=[]
    for p in C:
        if p[0]<=101:break
        if p in bad:continue
        if p not in G:
            for k in v.modes(p):
                if p==(103,102,60) and k=='hill':
                    check(v.gaps()[225-p[0]-p[1]]<p[2])
                    continue
                row=data.pop(0)
                check(tuple(row[0])==p and row[1]==k and row[2] in ('any','p2'))
                check(row[3]==('core+' if k=='hill' else 'near') and row[7]=='none')
                check(type(row[9])==bool)
                todo.append((row,bad|G if row[9] else bad.copy()))
        bad.add(p)
    check(not data and all(p[0]<=101 or p in bad for p in C))
    check([p for p in C if p[0]<=101]==[prag101.T,prag101.U])
    seen=[]
    with ProcessPoolExecutor(workers,initializer=v.m.regime,initargs=(False,True)) as pool:
        for (row,_),r in zip(todo,pool.map(job,todo),strict=True):
            print(tuple(row[0]),*row[1:4],*r,flush=True)
            seen.append(r)
    print('Vej',len(todo),'matrik',sum(t[0] for t in seen),'dvigov',sum(t[1] for t in seen),'maksimum',max(t[3] for t in seen))
    print('Po PRAG101, samo veje za bližnje 101, ima vsaka 265-kapa oddaljeno podkapo velikosti',101)
    print('Ob dodatnem P101 velja a(7) <=',N-1)
if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
