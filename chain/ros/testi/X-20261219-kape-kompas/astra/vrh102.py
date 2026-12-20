"""Od prve kritične smeri do največjega profila pri 267. Glej VRH102.md."""
from pathlib import Path
import sys
import json
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,str(Path(__file__).resolve().parent))
import nujni102 as v
from meja import check

def verify(workers):
    N=267
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    P=v.m.profiles(N,112)
    C=v.m.critical(N,112,7,P)
    bad={q for q in C if q[0]>=103}
    check(all(q in bad for q in P if q[1]>=103))
    todo=[]
    for p in P:
        if p[0]<=102:break
        if p in bad:continue
        for k in v.modes(p):
            row=data.pop(0)
            check(tuple(row[0])==p and row[1]==k and row[2]=='any')
            check(row[3]==('del' if k=='hill' else 'near'))
            todo.append((row,bad.copy()))
        bad.add(p)
    check(not data and all(p[0]<=102 or p in bad for p in P))
    with ProcessPoolExecutor(workers,initializer=v.m.regime,initargs=(False,True)) as pool:
        out=[]
        for (row,earlier),r in zip(todo,pool.map(v.job,todo),strict=True):
            print(tuple(row[0]),row[1],*r,flush=True)
            out.append(r)
    print('Vej',len(out),'matrik',sum(t[0] for t in out),'dvigov',sum(t[1] for t in out),'maksimum',max(t[2] for t in out))
    check(max(p[0] for p in P if p not in bad)==102)
    print('Ob P103 in s≤41 za oddaljeno 102 ter NUJNI102 je največji rez pri',N,'enak',max(p[0] for p in P if p not in bad))
if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
