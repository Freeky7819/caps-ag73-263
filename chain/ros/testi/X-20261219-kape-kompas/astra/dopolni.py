"""Sklep pri 105 po izključitvi velikih rezov. Predpostavke v DOPOLNITEV.md."""
import sys
import json
from itertools import product, permutations
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import meja as m
from meja import check, entries, layer, sort, vh
from tipi41 import allhist,T
from face import dot


def layouts(t,mode,allowed):
    X=layer(5,t[0],mode)
    Y=[p for y in layer(5,t[1],'') for p in ([y,y[::-1]] if y[0]>y[1]>y[2] else [y])]
    Z=[p for z in layer(5,t[2],'') for p in sorted(set(permutations(z)))]
    good={(i,j,k) for i,j,k in product(range(21),repeat=3)
          if i+j+k<=45 and m.fits5((i,j,k),'')}
    for x,y,z in product(X,Y,Z):
        for r in range(3):
            lines=[(x[i],y[(i+r)%3],z[(i-r)%3]) for i in range(3)]
            if not all(q in good for q in lines):break
            if sort(map(sum,lines)) not in allowed:break
        else:yield x,y,z


def coefficients(t,mode,X,terms):
    a,b,c=t
    x,y,z=X
    cr=sum(x[i]*y[j]*z[(-i-j)%3] for i,j in product(range(3),repeat=2))
    E=entries(x,5,mode)+entries(y,5,'')+entries(z,5,'')+[363*cr-120*a*b*c]
    s=tuple((p[1]-p[2])%3 for p in X)
    L=[]
    for u in terms:
        i=(b*u[1]+2*c*u[2])%3
        h=121*X[i][dot(u,s)]-40*t[i]
        L.extend([h,81-h])
    if mode=='full':
        for n,p in ((b,y),(c,z)):
            L.append(n*n+54*n-121*(min(x)<=9)*vh(p)[0])
    return E,L


def endgame(t,mode,support,H,W):
    terms=[u for u in product(range(3),repeat=3) if dot(u,t)==1]
    count=active=0
    peak=None
    check(len(W)==len(H))
    for X in layouts(t,mode,support):
        count+=1
        E,L=coefficients(t,mode,X,terms)
        h=T.index(sort(X[int(t[0]==42)])) if t[1]==41 else None
        if count==1:
            # Zložimo člen iz histograma v konstanto za vsako njegovo vrednost.
            banks=[[] for _ in T] if h is not None else [[]]
            for w,hist in zip(W,H):
                hit=[(i,r) for i,r in enumerate(hist) if r]
                check(len(w)==len(E)+len(hit)+len(L) and all(type(z)==int for z in w))
                check(all(z>=0 for z in w[len(E)+len(hit):]))
                coeff=w[:len(E)]+w[len(E)+len(hit):]
                if not hit:
                    check(h is None)
                    banks[0].append((coeff,0))
                else:
                    check(h is not None)
                    pairs=list(zip(hit,w[len(E):]))
                    shift=sum(r*v for (_,r),v in pairs)
                    for (i,_),v in pairs:banks[i].append((coeff,121*v-shift))
        vec=E+L
        for coef,cost in banks[h or 0]:
            r=cost+sum(a*b for a,b in zip(coef,vec))
            check(r<0,(t,mode,X,r))
            active+=1
            if peak is None or r>peak:peak=r
    check(active>0)
    print(t,mode,'matrik',count,'vej',len(W),'izračunov',active,'maksimum',peak,flush=True)
    return active


def verify():
    m.regime(False)
    H=allhist()
    data=json.loads(Path(__file__).with_name('d105.json').read_text(encoding='ascii'))
    ws={(tuple(p),mode):w for p,mode,w in data}
    check(len(ws)==len(data))
    allowed={t for t in layer(6,105,'nc',True) if t[0]<=42}
    cnt=0
    for t in m.critical(105,42,6,allowed):
        check(t[1]<=41)
        for mode in m.fullmode(t[0]):
            cnt+=endgame(t,mode,allowed,H if t[1]==41 else [()],ws.pop((t,mode)))
        allowed.remove(t)
    check(not ws)
    print('Dopolnitev 105, vseh izračunov',cnt,flush=True)
    return 105

if __name__=='__main__':verify()
