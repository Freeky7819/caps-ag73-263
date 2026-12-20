"""Izbrisi in dva vzporedna oddaljena 104-reza pri 270. Glej P103.md."""
import sys
from pathlib import Path
from math import comb
sys.path.insert(0,str(Path(__file__).resolve().parent))
from meja import check,grids,profiles,regime
from zid import read,extend,support
from naboj import rule,charge


def parallel():
    t=(104,104,62)
    modes=('nc','nc','any')
    regime(False)
    absent={p for p in profiles(sum(t),112) if p[1]>=104}
    for a,b,c in absent:
        check(224-a-b<=16 and c>27)
    # Na vseh prečnih smereh je vsak rez velikosti vsaj 104 bližnji.
    left={0,3**5}
    bounds=[]
    for k,lim,w in read('vzporedna'):
        left.remove(k)
        check(type(k)==type(lim)==int and lim>=0 and len(w)==27)
        check(all(type(q)==int for q in w) and w[-1]>=0)
        def extension(t,modes,rows):
            rows,bonus,g,c0=extend(w[8:-1]+[0,0])(t,modes,rows)
            def value(X):
                d=sum(x[1]-x[2] for x in X)%3
                return bonus(X)+w[7]*(364*(d!=0)-k)
            return rows,value,g,c0
        count,peak=grids(t,modes,6,'base',w[:7],absent,{},extension=extension,
                         rule=rule,charge=charge,penalty=w[-1],limit=lim)
        check(count>0 and peak<0)
        print('Neničelnih projekcij',k,'matrik',count,'maksimum',peak,
              'dodatnih smeri vsaj',lim+1,flush=True)
        bounds.append(lim+1)
    check(not left)
    return min(bounds)


def ceil(a,b):
    return -(-a//b)


def verify(directions):
    check(type(directions)==int and directions>=2)
    extra=parallel()
    m=min(c for a,b,c in support())
    check(m>0 and 104>2*45)
    # s = 0, 1, 2 nevzporedna, 2 vzporedna, vsaj 3.
    cases=[(0,ceil(270*directions,270-103)),(1,ceil(104*(directions-1),104-m)),
           (2,directions-2),(2,extra),(3,0)]
    print('Najmanjši presek z nevzporednim rezom',m)
    print('Pari spodnjih mej za število dejanskih rezov (104,103)',cases)
    for j in (103,102,99):
        bounds=[s*comb(104,j)+r*comb(103,j) for s,r in cases]
        print('Pri 270 je oddaljenih',str(j)+'-podkap vsaj',min(bounds),'po vejah',bounds)


if __name__=='__main__':
    # Samostojni klic privzame rezultat naboj.py. Skupni ga izračuna.
    verify(52)
