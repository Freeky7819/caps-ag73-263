"""Izključitev velikosti 269 ob vhodnih lemah iz DVOJICA.md."""
import sys
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import meja as m
from prehod import cases,init,odd,rule,check
from naboj import ones
from zid import extend

def required(t):
    for k in cases(t):
        if t in ((108,101,60),(108,100,61),(107,100,62),(106,102,61),(106,100,63)):
            check(k==('hill','any','any') and 224-t[0]-t[1]<=18 and t[2]>45)
            yield t,('hill','p2','any')
        elif t==(103,102,64) and k[0]=='odd':
            yield t,('odd','p5','any')
            yield (102,103,64),('hill','odd','any')
        else:
            yield t,k

def run(task):
    t,k,bad,kind,extra,n,w=task
    check(kind=='base' or (kind=='del' and k[0]=='hill'))
    check(extra in ([],['aff'],['aff','odd']))
    check(all(type(z)==int for z in w))
    A=[]
    if 'odd' in extra:
        for i,v in enumerate(k):
            if v=='odd':
                check(t[i]==103)
                A.append((i,w[len(w)-k.count('odd')+len(A)]))
        check(A and all(h>=0 for i,h in A))
        w=w[:-len(A)]
    aff=[]
    if 'aff' in extra:
        check(len(w)>=20 and sum(t)%3)
        w,aff=w[:-20],w[-20:]
    def rows(t,modes,L):
        for i,v in enumerate(k):
            if v=='odd':
                check(t[i]==103)
                L[i]=[p for p in L[i] if odd(p)]
            elif v=='p2':
                check(100<=t[i]<=102)
                L[i]=[p for p in L[i] if p[0]+p[1]<=87]
            elif v=='p5':
                check(t[i]==102)
                L[i]=[p for p in L[i] if p[1]<=41 or (p[1]==42 and p[0]<=44)]
            elif v=='one':
                check(t[i]==103)
                if t[1]==102:L[i]=sorted(ones()[0])
        L,bonus,g,c=extend(aff)(t,modes,L)
        if not A:return L,bonus,g,c
        def add(X):
            return bonus(X)+sum(h*(1-364*int(max(X[i])>=43)) for i,h in A)
        return L,add,g,c
    modes=tuple(v if v in ('one','hill') else 'any' for v in k)
    cnt,peak=m.grids(t,modes,6,kind,w,bad,{},rule=rule,extension=rows)
    check(cnt==n and n>0 and peak<0,(t,k,cnt,n,peak))
    return cnt,peak

def verify(workers):
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    N=269
    bad,C=init(N)
    tasks=[]
    for p in C:
        for t,k in required(p):
            x,y,q,r,n,w=data.pop(0)
            check(tuple(x)==t and tuple(y)==k)
            tasks.append((t,k,bad.copy(),q,r,n,w))
        bad.add(p)
    check(not data)
    with ProcessPoolExecutor(workers,initializer=m.regime,initargs=(False,True)) as pool:
        out=[]
        for task,z in zip(tasks,pool.map(run,tasks),strict=True):
            print(task[0],task[1],task[3],task[4],*z,flush=True)
            out.append(z)
    print('Vej',len(tasks),'matrik',sum(n for n,h in out),'največja leva stran',max(h for n,h in out))
    print('Ob vhodih v DVOJICA.md je a(7) <=',N-1)
if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
