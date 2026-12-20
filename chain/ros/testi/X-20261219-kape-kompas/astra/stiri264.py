"""Zadnja kritična z največjo velikostjo 102. Najprej TRI264."""
from pathlib import Path
import sys
import json
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,str(Path(__file__).resolve().parent))
import sidro
import prva264
from sidro import v,check

def prior(X):
    # V prečnih smereh T,U,V so vse 102 oddaljene po TRI264.
    x,y,z=X
    for j in range(3):
        q=[(x[i],y[(i+j)%3],z[(i-j)%3]) for i in range(3)]
        n=list(map(sum,q))
        if max(n)==102 and min(n)<=62:
            if any(not sidro.vrh265.allowed(*p) for p,r in zip(q,n) if r==102):return None
    return 0

def job(args):
    record,bad=args
    if record[1]=='near':
        return prva264.job((record,bad))
    return sidro.task((record,bad),prior if record[1]=='D' else None)

def verify(workers):
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    _,C=v.init(264)
    bad={t for t in C if t[0]>102}
    check(all(p in bad for p in v.m.profiles(264,112) if p[1]>=103))
    todo=[]
    for b in (99,):
        t=(102,b,162-b)
        check(t in C and list(sidro.parts(t))==['D','B','M'])
        row=data.pop(0)
        check(tuple(row[0])==t and row[1]=='near' and row[3]=='near')
        todo.append((row,bad))
        for mode in sidro.parts(t):
            row=data.pop(0)
            check(tuple(row[0])==t and row[1:4]==[mode,None,True])
            todo.append((row,bad))
    check(not data)
    out=[]
    with ProcessPoolExecutor(workers,initializer=v.m.regime,initargs=(False,True)) as pool:
        for (row,_),r in zip(todo,pool.map(job,todo),strict=True):
            print(tuple(row[0]),row[1],*r,flush=True)
            out.append(r)
    print('Vej',len(out),'mrež',sum(t[0] for t in out),'dvigov',sum(t[-2] for t in out),'maksimum',max(t[-1] for t in out))
    print('Ob TRI264 so tudi pri W in zato v vseh kritičnih smereh pri 264 vsi sloji velikosti 102 oddaljeni.')
if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
