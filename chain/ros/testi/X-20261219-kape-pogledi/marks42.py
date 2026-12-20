from tagged import *
from orbits import deletions
from stars import A as ADD
def orient(x,s):
    if s:
        return tuple(sorted3(x))+((s*(x[1]-x[2]))%3,1)
    return tuple(sorted3(x))+(0,0)

def rooted(x,p):
    return tag_at(x,p,(x[1]-x[2])%3)
def tag_at(x,p,s):
    if s:
        return x[p],x[(p+s)%3],x[(p-s)%3],0
    return x[p],max(x[(p+1)%3],x[(p-1)%3]),min(x[(p+1)%3],x[(p-1)%3]),1
@lru_cache(None)
def xbank(kind,mode,which=-1):
    rows=[]
    for X in (deletions(3) if mode=='full' else [DELTA]):
        cols=[(a,b,42-a-b) for a,b in proj(X)]
        H=Counter(sorted3(x) for x in cols)
        index=hist()[42].index(H)
        if which<0 or which==index:
            rows.append(cols)
    tagger=orient if kind=="A" else rooted
    keys=sorted({tagger(x,k) for cols in rows for x in cols for k in R})
    lookup={x:tuple(1<<(8*keys.index(tagger(x,k))) for k in R) for cols in rows for x in cols}
    hs=set()
    for cols in rows:
        L=[lookup[x] for x in cols]
        for v in DOT:
            hs.add(sum(map(getitem,L,v)).to_bytes(len(keys),"little"))
    m.check(all(sum(h)==121 for h in hs))
    return keys,sorted(hs)
def bc_extra(t,X,mode):
    n=list(t)
    v=tuple((x[1]-x[2])%3 for x in X)
    r=[]
    for u in terms(t):
        j=(t[1]*u[1]+2*t[2]*u[2])%3
        i=dot(u,v)
        h=121*X[j][i]-40*n[j]
        p=X[j][i]
        sec=3*(121*p*(p-1)//2-13*n[j]*(n[j]-1)//2)-(n[j]-1)*h
        y,z=X[(j+1)%3],X[(j+2)%3]
        a,b=sum(y),sum(z)
        pair=121*sum(y[k]*z[(-i-k)%3] for k in R)-40*a*b
        r.extend((sec,(n[j]//2)*(81-h)-sec,pair,min(a,b)*(81-h)-pair))
        if mode=="full":
            w=81*121*(min(X[0])<=9)*p-81*19*n[j]-36*h
            r.extend((-w,w+81*9*22))
    return r
