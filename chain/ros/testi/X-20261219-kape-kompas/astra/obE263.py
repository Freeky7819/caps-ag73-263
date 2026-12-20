"""Pri prvi E ostaneta v F in G samo oddaljeni 101. Drugi veliki rez ni vsebovan."""
from pathlib import Path
import sys
import json
from itertools import product
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import trije263 as v
from trije263 import check,R
from sidro import marks


def points(t,w,lev):
    """Devet afinih težišč kot podseznam točk iz SIDRO."""
    if lev==0:return w,[]
    check(lev in (1,2))
    a,b,c=t
    split=len(w)-18*lev
    it=iter(w[split:])
    out=[]
    for i,j,k in product(R,repeat=3):
        q=(b*j-c*k)%3
        v=[0]*6
        if (a*i+b*j+c*k)%3==1:
            v[0],v[1]=next(it),next(it)
            if lev==2:v[2],v[4]=next(it),next(it)
        out+=v
        if q==0:out.extend([0]*7)
    check(next(it,None) is None)
    return w[:split],out

def run(row,bad):
    t,k,l,h,n,w,lev,hist=row
    core,u=points(t,w,lev)
    add=marks(tuple(t),u)
    def hook(x,y,z):
        return add(x,y,z,0,0,(x[1]-x[2])%3,(y[1]-y[2])%3,(z[1]-z[2])%3)
    return v.branch([t,k,l,h,n,core,hist],bad,hook if u else None)


def verify():
    data=json.loads((ROOT/'obE263.json').read_text('ascii'))
    jobs={(t,k,l,103) for t in (v.F,v.G) for k in ('M','B') for l in ('D','B0','M')}
    jobs.add((v.F,'D','M',103))
    jobs.add(((99,101,63),'M','D',103))  # V G obrnemo vlogi vrstic.
    check(len(data)==len(jobs) and {(tuple(t),k,l,h) for t,k,l,h,*_ in data}==jobs)
    bad=v.banned(v.E)
    out=[run(row,bad) for row in data]
    print('Vej',len(data),'mrež',sum(n for n,v0 in out),'maksimum',max(v0 for n,v0 in out))
    print('Ob prvi E v F in G ni bližnje 101. Niti 100 v F niti 99 v G ni vsebovana.')


if __name__=='__main__':
    verify()
