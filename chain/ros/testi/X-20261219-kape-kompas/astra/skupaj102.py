"""Skupna cena za P, Q in njune stike. Pogoji in navodila v SKUPAJ102.md."""
import json
import sys
from itertools import product, permutations, combinations
from pathlib import Path
from collections import Counter

sys.path.insert(0,str(Path(__file__).resolve().parent))
import meja as m
from meja import check
from dopolni import layouts,coefficients
from forma102 import profiles
from stik40_astra import P,Q,forms,base

R=range(3)
POINTS=list(product(R,repeat=2))
# Nivoji štirih normal na kvocientu, prikazani kot množice celic.
LEVELS=[[[i for i,(a,b) in enumerate(POINTS) if (a if j==0 else (b-(j-1)*a)%3)==h]
         for h in R] for j in range(4)]
CROSS={(i,h,j,k):next(iter(set(LEVELS[i][h])&set(LEVELS[j][k])))
       for i,j in permutations(range(4),2) for h,k in POINTS}

def observe(t,A):
    E,L=coefficients(t,'',A,forms(t))
    x,y,z=[(p[1]-p[2])%3 for p in A]
    if t==P:
        centers=x,y,z
        d=(x+y+z)%3
    else:
        centers=x,(z-x)%3,(-z)%3
        d=y
        L.append(121*int(not d)-40)
    q=[]
    for i,cell in enumerate(A):
        n=t[i]
        q.append((n-cell[centers[i]])%3)
        B,C=A[(i+1)%3],A[(i+2)%3]
        for j in R:
            h=(centers[i]+j*d)%3
            a=cell[h]
            H=121*a-40*n
            T=363*(a*(a-1)//2)-39*(n*(n-1)//2)-(n-1)*H
            J=121*sum(B[k]*C[(-k-h)%3] for k in R)-40*sum(B)*sum(C)
            L.extend([H,81-H,T,(n//2)*(81-H)-T,J,min(sum(B),sum(C))*(81-H)-J])
    a,b,c=q
    for i,j,k in product(R,repeat=3):
        if i+j+k:L.append(162-121*((i*a+j*b+k*c)%3))
    check(len(E)==7 and len(L)==98+(t==Q))
    return E+L

def labels(flat,heads,order):
    both=[i for i,t in enumerate(heads) if t in (P,Q)]
    for i,j in combinations(both,2):
        a,b=i,j
        if heads[i]==Q and heads[j]==P:a,b=j,i
        def options(v):
            u=order[v][:2]
            yield u
            if heads[v]==P:yield u[::-1]
        cases=[]
        for U,V in product(options(a),options(b)):
            s,t,u,v=[flat[CROSS[a,h,b,k]] for h,k in product(U,V)]
            if heads[a]==heads[b]:t,u=max(t,u),min(t,u)
            cases.append((s,t,u,v))
        yield ((heads[a]==Q)+(heads[b]==Q),*max(cases))

def total(t,flat,heads,order,rich):
    I=[i for i,h in enumerate(heads) if h==t]
    V=[0]*(105+(t==Q))
    for i in I:
        A=[tuple(flat[k] for k in LEVELS[i][h]) for h in order[i]]
        for B in ([A,[A[1],A[0],A[2]]] if t==P else [A]):
            V=[a+b for a,b in zip(V,observe(t,B),strict=True)]
    V.append(len(I)*(1-121*rich))
    for r,n in enumerate(t):
        if t==P and n==40:V.append(0)
        else:
            c=len(I)*n*(102-n)
            for i,j in combinations(I,2):
                k=CROSS[i,order[i][r],j,order[j][r]]
                c+=242*(102*flat[k]-n*n)
            V.append(c)
    return V

def all_grids():
    allowed={t for t in m.profiles(102,42) if t[1]<=40}
    for t in (P,Q):
        for A in layouts(t,'',allowed):
            flat=[A[i][j] for i,j in POINTS]
            sizes=[[sum(flat[k] for k in row) for row in B] for B in LEVELS]
            heads=[m.sort(v) for v in sizes]
            check(heads[0]==t and all(v in allowed for v in heads))
            if t==Q and P in heads:continue
            rich=sum(a>=41 for v in sizes for a in v)
            if rich>1:continue
            order=[sorted(R,key=lambda k:-v[k]) for v in sizes]
            yield t,flat,heads,order,rich

def verify(cert=None):
    # Za obstoj vsaj ene od P,Q zadošča prva cena iz STIK40.
    base(json.loads(Path(__file__).with_name('stik40.json').read_text('ascii'))[0])
    check(max(h[1]+2*h[2] for h in profiles(5))==162)
    table,weights=json.loads((Path(cert) if cert else Path(__file__).with_suffix('.json')).read_text('ascii'))
    needed=set(map(tuple,table))
    check(len(needed)==len(table)>0)
    check(all(len(t)==5 and all(type(x)==int for x in t) and t[0] in R and t[1]>=16 for t in needed))
    check(len(dict(weights))==len(weights) and all(type(i)==type(w)==int and 0<=i<219 and (i<14 or w>0)
          for i,w in weights))
    visited=Counter()
    removed=Counter()
    peak={}
    used=set()
    for t,F,H,O,r in all_grids():
        visited[t]+=1
        skip=needed.intersection(labels(F,H,O))
        if skip:
            removed[t]+=1
            used.update(skip)
            continue
        X=total(P,F,H,O,r)
        Y=total(Q,F,H,O,r)
        price=X[:7]+Y[:7]+X[7:]+Y[7:]
        check(len(price)==219)
        val=sum(price[i]*w for i,w in weights)
        check(val<0,(H,F,val))
        peak[t]=max(val,peak.get(t,val))
    check(used==needed)
    for t in (P,Q):
        check(visited[t]>removed[t]>0 and peak[t]<0)
        print(t,'mrež',visited[t],'z izbranim stikom',removed[t],'maksimum ostalih',peak[t])
    print('Mrež',sum(visited.values()),'zunaj izbora',sum(visited.values())-sum(removed.values()),
          'največja cena',max(peak.values()))
    for i,name in enumerate(('PP','PQ','QQ')):
        print(name,dict(sorted(Counter(t[1] for t in needed if t[0]==i).items())))
    print('Pod pogoji v SKUPAJ102.md je nujna ena od',len(needed),'navedenih mrež.')
if __name__=='__main__':verify(*sys.argv[1:])
