"""Nujne smeri in presek ≥16 pri 103. Vhodne leme v GOSTA103.md."""
from pathlib import Path
import sys
import json
from itertools import product
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'X-20261219-kape-pogledi'))
from views import m,diagrams,make,panel,generate,hist,sorted3,R

from face import DELTA,faces

def check(ok,why='napačno potrdilo'):
    if not ok:raise ValueError(why)
def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))
def weighted(w,e,b):
    check(len(w)==len(e)+len(b) and all(type(i)==int for i in w))
    check(all(i>=0 for i in w[len(e):]))

def overlap(X,short):
    # Štiri premice skozi istega od devetih razredov točk.
    for i,j in product(R,repeat=2):
        if X[i][j]>=15:
            v=[sum(X[i])]+[sum(X[k][(j+r*(k-i))%3] for k in R) for r in R]
            if X[i][j]>=16 and sum(n>=41 for n in v)>=2:return True
            if short and v.count(41)>=2:return True
    return False

def simple(t,mode,row,e,b,kind):
    need,mul,w=row
    check(type(need)==type(mul)==int and mul>0)
    check(1<=need<=364 if kind else need==0)
    n=len(e)+len(b)
    weighted(w[:n],e,b)
    add=[]
    for i,k in enumerate(t):
        if k<41:continue
        H=panel(k,mode if not i else '',-1)
        keys=sorted(set().union(*H))
        vals=w[n:n+len(keys)]
        check(len(vals)==len(keys) and all(type(x)==int for x in vals))
        f=dict(zip(keys,vals))
        check(all(sum(h[q]*f[q] for q in h)>=0 for h in H))
        add.append((i,f))
        n+=len(keys)
    check(n==len(w))
    def score(V,X,crit,wide):
        a=dot(w[:len(V)],V)+121*sum(f[sorted3(X[i])] for i,f in add)
        if kind:a+=mul*(need-2-121*(wide if kind==1 else crit))
        return a
    return score

def section(rows,e,b):
    from tagged import bank
    H=hist()[41]
    check(len(rows)==len(H))
    output=[]
    names=[]
    for j,(mark,w,u) in enumerate(rows):
        check(type(mark)==int and mark in (0,1))
        weighted(w,e,b)
        if mark:
            names.append(j)
            keys,G,z=bank(j)
            G=G+[z]
        else:
            keys=sorted(H[j])
            G=[[H[j][k] for k in keys]]
        check(len(keys)==len(u) and all(type(x)==int for x in u))
        check(min(dot(a,u) for a in G)>=0)
        output.append((H[j],mark,w,dict(zip(keys,u))))
    print('Označeni histogrami',names,flush=True)
    return output

def verify(short=False):
    if not short:from tagged import tag
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    check(generate()==hist() and Counter(tuple(map(len,F)) for F in faces(DELTA))==m.DELTA)
    A={p for p in m.profiles(103,42) if p[1]<=41}
    C=m.critical(103,42,6,A)
    print('Kritične smeri med',len(A),'profili',C,flush=True)
    check(len(C)==7)
    lower=[]
    total=0
    for t in C:
        for mode in m.fullmode(t[0]):
            tt,mm,rows=data.pop(0)
            check(tuple(tt)==t and mm==mode)
            plain=len(rows)==1
            check(plain or len(rows)==3)
            split=not plain and t==(41,40,22)
            if short and split:
                rows[2]=json.loads(Path(__file__).with_name('kratko103.json').read_text('ascii'))
                split=False
            count=free=0
            peak=None
            for X,p in diagrams(t,mode,A):
                e,b=make(t,mode,X,p)
                V=e+b
                if count==0:
                    kinds=[0] if plain else [1,2] if split else [1,2,0]
                    scores=[simple(t,mode,row,e,b,k) for k,row in zip(kinds,rows[:len(kinds)],strict=True)]
                    if split:
                        cases=section(rows[2],e,b)
                        used=[0]*len(cases)
                count+=1
                crit=sum(q in C for q in p)
                wide=sum(q[0]>=41 for q in p)
                hit=overlap(X,short)
                values=[s(V,X,crit,wide) for k,s in zip(kinds,scores) if k or plain or not hit]
                if not hit:
                    free+=1
                    if split:
                        v=tuple((u[1]-u[2])%3 for u in X)
                        label=sorted3(X[0])
                        key=tag(X[0],(-v[0]+v[1]+v[2])%3)
                        for j,(H,mark,w,f) in enumerate(cases):
                            if label in H:
                                values.append(dot(V,w)+f[key if mark else label])
                                used[j]+=1
                check(values and max(values)<0,(t,mode,X,values))
                total+=len(values)
                peak=max(values) if peak is None else max(peak,max(values))
            check(count and (not split or all(used)))
            if not plain:lower.append([rows[0][0],rows[1][0]])
            print(t,mode,count,free,'izločeno' if plain else lower[-1],'največ',peak,flush=True)
        A.remove(t)
    check(not data and lower)
    print('Celoštevilskih preizkusov',total)
    print('Najmanj širokih in kritičnih smeri pri 103 ob r≤42 in s≤41',list(map(min,zip(*lower))))
    if short:
        print('Stik velikosti ≥16 pri dveh 41+ ali natanko 15 pri paru 41 in 41.')
    else:
        print('Ob istih pogojih obstajata prečna reza velikosti ≥41 s presekom ≥16.')
if __name__=='__main__':verify('--kratko' in sys.argv)
