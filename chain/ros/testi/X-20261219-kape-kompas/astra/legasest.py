"""Vsi histogrami z lego središča za šest izbrisov iz 112-kape."""
import sys
from pathlib import Path
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lega import facts, deletions, P, DOT, A, check, labels
from collections import Counter

@lru_cache(None)
def tables():
    # Bajt na normalo. Zapis po šestih izbrisih je 64*posebna + 7*d0 + d1.
    base=int.from_bytes(bytes(64*(c==22) for c,r,_ in facts()),'little')
    words={x:int.from_bytes(bytes((7,1,0)[DOT[u][x]] for u in P),'little') for x in A}
    kinds={}
    for s,c,r in ((0,40,36),(1,22,45)):
        for i in range(7):
            for j in range(7-i):
                k=6-i-j
                kinds[64*s+7*i+j]=(s,c-i,r-min(j,k),r-max(j,k))
    keys=sorted(set(kinds.values()))
    check(len(keys)==32 and len(P)==364)
    # Na oznako 9 bitov. Največji števec je 364, zato prenosa ni.
    tab={i:1<<(9*keys.index(q)) for i,q in kinds.items()}
    at=tab.__getitem__
    entries=set()
    n=0
    for d in deletions(6):
        w=base+sum(map(words.__getitem__,d))
        code=sum(map(at,w.to_bytes(364,'little')))
        if n%100000==0:
            h=Counter(labels(d))
            check(code==sum(h[k]<<(9*i) for i,k in enumerate(keys)))
        entries.add(code)
        n+=1
    H=[{k:(c>>(9*i))&511 for i,k in enumerate(keys) if (c>>(9*i))&511} for c in sorted(entries)]
    check(all(sum(h.values())==364 for h in H))
    check(n==1719639 and len(H)==10968)
    return H

if __name__=='__main__':print('Histogramov za šest izbrisov',len(tables()))
