"""Pregled največje smeri pri 265. Dopolnjeni histogrami iz VRH265.md."""
import sys
import json
from pathlib import Path
from math import comb
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,str(Path(__file__).resolve().parent))
import ista
from ista import v,check

def restore(a,prices):
    # Vsak šestčlanski podizbor prvotnih izbrisov da veljaven histogram.
    check(101<=a<=105 and all(type(x)==int for x in prices))
    F=v.vf(106,'hill','hist',prices)
    @lru_cache(None)
    def adjustment(x,i):
        sp=min(x)<=22
        c,r=(22,45) if sp else (40,36)
        d,e,f=c-x[i],r-x[(i+1)%3],r-x[(i+2)%3]
        check(min(d,e,f)>=0 and d+e+f==112-a)
        n=val=0
        for g in range(d+1):
            for j in range(e+1):
                k=6-g-j
                if not 0<=k<=f:continue
                q=comb(d,g)*comb(e,j)*comb(f,k)
                n+=q
                val+=q*F[int(sp),c-g,r-min(j,k),r-max(j,k)]
        check(n==comb(112-a,6))
        return val
    return adjustment

def allowed(a,b,c):
    return max(a,b,c)<=42 and 102-max(a,b,c)-min(a,b,c)<=40

def test(X):
    # V prečnih smereh iz četverice mora imeti vsak sloj z vsoto 102
    # dovoljeno notranjo trojico po MNOZICA in DVE41.
    x,y,z=X
    for j in range(3):
        a,b=x[0]+y[j]+z[-j],x[1]+y[(1+j)%3]+z[(1-j)%3]
        c=265-a-b
        if a!=102 and b!=102 and c!=102:continue
        if max(a,b,c)!=102 or min(a,b,c)>64:continue
        for i,k in enumerate((a,b,c)):
            if k==102 and not allowed(x[i],y[(i+j)%3],z[(i-j)%3]):return False
    return True

def job(args):
    row,bad=args
    bonus=None
    if row[3]=='sub+':
        bonus=restore(row[0][0],row[6])
        row[3],row[6]='core+',[]
    extra=row[7]=='four'
    if extra:
        check(row[0][0]==104 and row[3]=='core+')
        row[7]='echo'
    return v.calculate(row,bad,npoints=265,echo=ista.echo,addon=bonus,gridtest=test if extra else None)

def verify(workers):
    N=265
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    P=v.m.profiles(N,112)
    C=v.m.critical(N,112,7,P)
    bad={q for q in C if q[0]>=103}
    check(all(q in bad for q in P if q[1]>=103))
    todo=[]
    for p in P:
        if p[0]<=103:break
        if p in bad:continue
        for k in v.modes(p):
            row=data.pop(0)
            check(tuple(row[0])==p and row[1]==k and row[2]=='any')
            check(row[7] in ('none','echo','four') and row[-1] is True)
            todo.append((row,bad.copy()))
        bad.add(p)
    check(not data and all(p[0]<=103 or p in bad for p in P))
    out=[]
    with ProcessPoolExecutor(workers,initializer=v.m.regime,initargs=(False,True)) as pool:
        for (row,_),r in zip(todo,pool.map(job,todo),strict=True):
            print(tuple(row[0]),*row[1:4],row[7],*r,flush=True)
            out.append(r)
    print('Vej',len(out),'matrik po filtru',sum(t[0] for t in out),'dvigov prej',sum(t[1] for t in out),'potem',sum(t[2] for t in out),'maksimum',max(t[3] for t in out))
    left=[p for p in P if p not in bad]
    print('Ob vhodih v ISTA, MNOZICA in VRH265 je največji rez pri',N,'velik največ',max(p[0] for p in left))

if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
