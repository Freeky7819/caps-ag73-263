"""Primerjaj 5D histograme s potjo do Carbonovega certifikat.json."""
import sys
import json
from pathlib import Path
from itertools import combinations
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from tipi41 import P,DELTA,V,N,dot,vec,T,allhist,sort,check


def h42():
    dirs=[vec(i) for i in V if i<N[i]]
    levels={x:bytes(dot(u,vec(x)) for u in dirs) for x in set(P)|set(DELTA)}
    def count(X):
        return [tuple(col.count(i) for i in range(3)) for col in zip(*(levels[x] for x in X))]
    base=count(P)
    yield Counter(map(sort,count(DELTA)))
    for triple in combinations(P,3):
        deleted=count(triple)
        yield Counter(sort([i-j for i,j in zip(u,v)]) for u,v in zip(base,deleted))


def verify(path):
    data=json.loads(Path(path).read_text('utf-8-sig'))
    for n in (41,42):
        table=data['H5_'+str(n)]
        keys=[sort(p) for p in table['profiles']]
        check(len(set(keys))==len(keys))
        rows=set()
        actual=set()
        H=(Counter(dict(zip(T,h))) for h in allhist()) if n==41 else h42()
        for h in H:
            row=tuple(h[k] for k in keys)
            check(sum(row)==121)
            rows.add(row)
            actual.update(k for k in h if h[k])
        check(actual<=set(keys))
        check(sorted(rows)==sorted(map(tuple,table['histograms'])))
        print(n,'stolpcev',len(keys),'uporabljenih',len(actual),'ujemajočih se histogramov',len(rows))


if __name__=='__main__':verify(sys.argv[1])
