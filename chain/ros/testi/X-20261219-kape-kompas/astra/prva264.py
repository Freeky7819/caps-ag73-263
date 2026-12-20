"""Osnovne izločitve pri 264. Dodatne veje obravnava SIDRO."""
from pathlib import Path
import sys
import json
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,str(Path(__file__).resolve().parent))
import vrh265
from vrh265 import v,check,ista

def job(args):
    row,bad=args
    t,k,s,kind,count,w,f,view,kept,tight=row
    check(s=='any' and tight is True and sum(t)==264)
    check(view=='echo' or kind=='del' and view=='none')
    if kind=='near' and any(x%3 for x in t):
        check(len(w)==31)
        row[5]=w[:25]+[0,0]+w[25:]
    if kind.endswith('+'):row[5]=w+[0,0]
    func=None
    if kind in ('sub','sub+'):
        func=vrh265.restore(t[0],f)
        row[3]='core'+kind[3:]
        row[6]=[]
    return v.calculate(row,bad,npoints=264,echo=ista.echo,addon=func)

def execute(todo,workers):
    out=[]
    with ProcessPoolExecutor(workers,initializer=v.m.regime,initargs=(False,True)) as pool:
        for (row,_),r in zip(todo,pool.map(job,todo),strict=True):
            print(tuple(row[0]),row[1],row[3],*r,flush=True)
            out.append(r)
    print('Vej',len(out),'mrež',sum(t[0] for t in out),'dvigov prej',sum(t[1] for t in out),
          'potem',sum(t[2] for t in out),'maksimum',max(t[3] for t in out),flush=True)

def other():
    return [(104,102,58)]+[(104,b,160-b) for b in (100,99,98)]+[(103,b,161-b) for b in range(102,97,-1)]+[(102,102,60)]

def verify(workers):
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    bad,C=v.init(264)
    check(all(q in C for q in v.m.profiles(264,112) if q[1]==103))
    bad.update(q for q in C if q[1]==103)
    todo=[]
    for p in C:
        if p in bad or p[0]<=101:continue
        if p[1]<103:
            for k in v.modes(p):
                if k=='hill' and p in other():continue
                row=data.pop(0)
                check(tuple(row[0])==p and row[1]==k)
                todo.append((row,bad.copy()))
        bad.add(p)
    check(not data and len(todo)==59 and len(other())==10)
    execute(todo,workers)
    print('Za prvo kritično pri 264 s prvim bližnjim slojem velikosti vsaj 102 ostane največ',len(other()),'profilov, vsi z vsebovanim prvim slojem.')
if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
