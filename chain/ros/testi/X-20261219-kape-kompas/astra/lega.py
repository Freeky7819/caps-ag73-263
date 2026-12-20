"""Lega središča v vseh rezih 107 in 108 ter pri eni izjemi v 102 in 103."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from geometry import P,DOT,NEG,V,ADD,E,check,product,permutations,image
from pairs import A
from collections import Counter
from functools import lru_cache

@lru_cache(None)
def actions():
    # Dejanski generatorji zadostujejo, popolnost grupe ni potrebna.
    from blizu import group
    alph=sorted(A)
    table={x:i for i,x in enumerate(alph)}
    reference=alph[0]
    seen=set()
    H=[]
    for T in group():
        x=0
        for v,r in zip(V[reference],T):
            if v:x=ADD[x][r if v==1 else NEG[r]]
        if x not in seen or x==reference:
            f=image(T)
            check(len(set(f))==729 and set(f[i] for i in alph)==set(alph) and f[reference]==x)
        seen.add(x)
        if x==reference:
            H.append(bytes(table[f[j]] for j in alph))
    check(seen==set(alph) and len(H)==720)
    return alph,H

def deletions(d):
    A,H=actions()
    def go(t,G):
        if len(t)==d:
            yield tuple(A[i] for i in t)
            return
        done=set()
        for u in range(t[-1]+1,len(A)):
            if u in done:continue
            orb={g[u] for g in G}
            done.update(orb)
            if min(orb)==u:
                yield from go(t+(u,),[g for g in G if g[u]==u])
    yield from go((0,),H)
@lru_cache(None)
def facts():
    base=[]
    for u in P:
        x=sum(DOT[u][i]==0 for i in A)
        check(x in (40,22))
        r=(112-x)//2
        base.append((x,r,r))
    return base

def labels(D,plus=None):
    check(set(D)<=set(A) and len(set(D))==len(D) and plus not in A)
    for u,(c,r,_) in zip(P,facts()):
        vals=[c,r,r]
        for x in D:vals[DOT[u][x]]-=1
        if plus is not None:vals[DOT[u][plus]]+=1
        yield int(c==22),vals[0],max(vals[1:]),min(vals[1:])

@lru_cache(None)
def options(a,one=False):
    if one:
        source=[(s,y) for row in Path(__file__).with_name('razredi.txt').read_text('ascii').splitlines() for n,y,j,*s in [tuple(map(int,row.split()))] if n==a]
        check(a==103 and len(source)==18 or a==102 and len(source)==853)
    else:
        source=[(d,None) for d in deletions(112-a)]
    H=set()
    for s,y in source:
        check(len(s)==112-a+int(one))
        h=Counter(labels(s,y))
        H.add(tuple(sorted(h.items())))

    return [dict(h) for h in sorted(H)]
