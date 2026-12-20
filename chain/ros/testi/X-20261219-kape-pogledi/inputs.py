"""Shared interface to the classified 5-flat inputs in the lab."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
src=here.parent/"X-20261219-kape-kompas"/"astra"
sys.path.insert(0,str(src))
import meja as m
from dopolni import layouts,coefficients
from tipi41 import allhist,T
from stars import P,V,N
from face import dot,vec
from itertools import product,combinations
from collections import Counter
import json

U=sorted((p for p in m.profiles(104,42) if p[1]<=41),reverse=True)
CR=m.critical(104,42,6,set(U))
def generate():
    data=allhist()
    H41=[{p:n for p,n in zip(T,row) if n} for row in data]
    dirs=[vec(i) for i in V if i<N[i]]
    columns=[[dot(vec(x),u) for u in dirs] for x in P]
    full=[[a.count(i) for i in range(3)] for a in zip(*columns)]
    hist=set()
    for x,y,z in combinations(columns,3):
        h=Counter()
        for v,a,b,c in zip(full,x,y,z):
            r=v.copy()
            r[a]-=1
            r[b]-=1
            r[c]-=1
            h[tuple(sorted(r,reverse=True))]+=1
        hist.add(tuple(sorted(h.items())))
    return {41:H41,42:[dict(h) for h in sorted(hist)]+[m.DELTA]}

def code(H):
    return {str(k):[[[*p,v] for p,v in sorted(h.items())] for h in rows] for k,rows in H.items()}

def read():
    return {int(k):[{tuple(a[:3]):a[3] for a in row} for row in rows] for k,rows in
            json.loads((here/"rezultati/hist.json").read_text()).items()}

if __name__=="__main__":
    H=generate()
    print({k:len(v) for k,v in H.items()})
    for k,v in H.items():
        print(k,Counter(sum(g for p,g in h.items() if p[0]>=18) for h in v))
    (here/"rezultati").mkdir(exist_ok=True)
    (here/"rezultati/hist.json").write_text(json.dumps(code(H),separators=(',',':'))+"\n")
