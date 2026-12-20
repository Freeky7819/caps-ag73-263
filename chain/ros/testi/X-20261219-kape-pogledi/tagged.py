"""Exact projection banks based on the 41-cap classification."""
from orbits import deletions
from views import *
from face import DELTA
from tipi41 import ABC,records
from itertools import permutations
from operator import getitem

D=[vec(i) for i in V if i<N[i]]
DOT=[bytes(dot(vec(x),u) for u in D) for x in V]
# For 41 points the counter in each byte is at most 41.
POINT=[sum(1<<(16*j+8*k) for j,k in enumerate(d) if k<2) for d in DOT]
LABEL={(a,b):sorted3((a,b,41-a-b)) for a in range(21) for b in range(21)
       if 1<=41-a-b<=20}

def proj(Y):
    u=sum(POINT[x] for x in Y).to_bytes(242,"little")
    return zip(u[::2],u[1::2])

def models():
    raw=records()
    yield from map(bytes.fromhex,ABC)
    for i in range(0,len(raw),41):
        yield raw[i:i+41]
    for x in DELTA:
        yield (set(DELTA)-{x})
    yield from deletions()

@lru_cache(None)
def classes():
    H=hist()[41]
    which={tuple(sorted(h.items())):j for j,h in enumerate(H)}
    output=[set() for h in H]
    # The independent enumeration of the (20,20,1) family in allhist
    # already gives a histogram. The only possible index for it is 43.
    m.check([j for j,h in enumerate(H) if (20,20,1) in h]==[43])
    total=0
    for Y in models():
        c=Counter(LABEL[t] for t in proj(Y))
        j=which[tuple(sorted(c.items()))]
        output[j].add(tuple(sorted(Y)))
        total+=1
    m.check(all(output[:43]))
    print("classified records + representatives",total,flush=True)
    return output

def tag(y,s):
    i=2*(y[1]-y[2])%3
    if s:
        return (y[i],y[(i+s)%3],y[(i-s)%3],0)
    a,b=y[(i+1)%3],y[(i-1)%3]
    return (y[i],max(a,b),min(a,b),1)

@lru_cache(None)
def bank(j):
    m.check(0<=j<43)
    types=[r for p in hist()[41][j] for r in permutations(p)]
    keys=sorted({tag(y,s) for y in types for s in R})
    price={p:1<<(8*i) for i,p in enumerate(keys)}
    lut={y[:2]:tuple(price[tag(y,s)] for s in R) for y in types}
    words=set()
    z=None
    for Y in classes()[j]:
        T=[lut[p] for p in proj(Y)]
        z1=sum(map(getitem,T,DOT[0]))
        m.check(z is None or z==z1)
        z=z1
        words.update(sum(map(getitem,T,u)) for u in DOT[1:])
    counts=sorted(v.to_bytes(len(keys),"little") for v in words)
    zero=z.to_bytes(len(keys),"little")
    m.check(all(sum(c)==121 for c in counts+[zero]))
    return keys,counts,zero

if __name__=="__main__":
    for j in range(43):
        keys,H,zero=bank(j)
        print(j,len(classes()[j]),len(H),len(keys),flush=True)
