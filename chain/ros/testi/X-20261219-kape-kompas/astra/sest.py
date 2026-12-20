"""Ponovitev na ravni 106 iz iis:2612.01418 z lastnimi utežmi."""
import json
from itertools import product
from pathlib import Path
from collections import Counter

def check(ok):
    if not ok:raise ValueError("napaka pri dopolnitvi 106")

LABELS=((18,18,5),(18,17,6),(18,16,7))
CASES=((),(4,0,4),(2,7,2),(2,4,6),(1,1,8),(1,1,6))
NO19=((45,41,20),(45,40,21),(44,41,21))

def hists():
    args=[v for v in product(range(3),repeat=5) if v<tuple(-x%3 for x in v)]
    out=set()
    for a in product(range(3),repeat=5):
        h=Counter(sum(u*x*x for u,x in zip(a,v))%3 for v in args)
        out.add((h[1],h[2]))
    check(len(out)==11)
    return out

def additions(t,Y,w,ban,H,U):
    check(all(type(i)==int for i in w))
    check(not ban or t in NO19)
    if H is not None:check(ban and t[1]==41 and H in CASES)
    if ban:Y=[y for y in Y if y[0]<19]
    if H==():Y=[y for y in Y if y!=LABELS[0]]
    terms=[]
    for c in product(range(3),repeat=3):
        if sum(u*n for u,n in zip(c,t))%3==1:
            i=sum(j*u*n for j,(u,n) in enumerate(zip(c,t)))%3
            terms.append((c,i))
    check(len(terms)==9)
    extra=len(H or ())+len(U or ())+2*len(terms)
    ws=w[-extra:]
    check(len(ws)==extra and min(ws[-18:])>=0)
    def bonus(rows):
        v=iter(ws)
        s=0
        y=tuple(sorted(rows[1],reverse=True))
        for p,k in zip(LABELS,H or ()):
            s+=next(v)*(121*int(y==p)-k)
        if U:
            q=(41-y[(2*(y[1]-y[2]))%3])%3
            for i,k in enumerate(U,1):s+=next(v)*(121*int(q==i)-k)
        for c,i in terms:
            j=sum(u*(x[1]-x[2]) for u,x in zip(c,rows))%3
            x=121*rows[i][j]-40*t[i]
            s+=next(v)*x+next(v)*(81-x)
        return s
    return w[:-extra],bonus,Y

def verify106(m):
    data=json.loads(Path(__file__).with_name('d106.json').read_text(encoding='ascii'))
    ws={(tuple(p),a,b,ban,None if H is None else tuple(H),None if U is None else tuple(U)):w
        for p,a,b,ban,H,U,w in data}
    check(len(data)==len(ws))
    T=dict.fromkeys(m.layer(6,106,'nc',False),0)
    absent=set()
    count=0
    Q=hists()
    for p in m.critical(106,45,6,T):
        for a,b in product(m.fullmode(p[0]),m.fullmode(p[1])):
            ban=p in NO19
            for H in CASES if ban and p[1]==41 else (None,):
                key=p,a,b,ban,H
                for U in (None,) if key+(None,) in ws else Q:
                    check(U is None or H is not None)
                    h,_=m.grids(p,(a,b,''),5,'base',ws.pop(key+(U,)),absent,{},T,(ban,H,U))
                    count+=h
        absent.add(p)
    check(not ws)
    print('Dopolnitev 106, vej',len(data),'matrik',count,flush=True)
