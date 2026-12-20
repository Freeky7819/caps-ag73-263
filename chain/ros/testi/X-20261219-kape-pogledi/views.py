"""Exact local tables. No LP calls. All inequalities are written >= 0."""
from inputs import *
from functools import lru_cache

R=range(3)
def sorted3(x):
    return tuple(sorted(x,reverse=True))

@lru_cache(None)
def hist():
    return read()

@lru_cache(None)
def panel(t,kind,which):
    if t<41:
        return ()
    hs=hist()[t]
    if t==42:
        hs=hs[:-1] if kind=="full" else hs[-1:] if kind=="delta" else hs
    if which>=0:
        hs=[hs[which]]
    return tuple(hs)

@lru_cache(None)
def rows_allowed(n,kind=""):
    if n<41:
        return {p for p in m.profiles(n,20)}
    return set().union(*panel(n,kind,-1))

def others(X):
    x,y,z=X
    return [tuple((x[i],y[(i+r)%3],z[(i-r)%3]) for i in R) for r in R]

def cross(X):
    return tuple(sorted3(map(sum,lines)) for lines in others(X))

def blank(t,mode):
    return [i for i,n in enumerate(t) if n>=41]

def mask(X,kind):
    return all(sorted3(q) in rows_allowed(sum(q),kind if i==0 else "")
               for i,q in enumerate(X) if sum(q)>=41)

@lru_cache(None)
def sig(u):
    return U.index(u)

def diagrams(t,mode,allowed):
    cuts={n:rows_allowed(n) for n in (41,42)}
    for X in layouts(t,mode,set(allowed)):
        if not mask(X,mode):
            continue
        p=[]
        for lines in others(X):
            S=tuple(map(sum,lines))
            if any(n>=41 and sorted3(q) not in cuts[n] for q,n in zip(lines,S)):
                break
            p.append(sorted3(S))
        else:
            yield X,tuple(p)

@lru_cache(None)
def terms(t):
    return tuple(u for u in product(R,repeat=3) if dot(u,t)==1)

def make(t,mode,X,p):
    return coefficients(t,mode,X,terms(t))
