"""Pet celoštevilskih enačb za dva sloja projekcije. Dokaz v VRNITEV.md."""
import sys
import json
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from meja import profiles,vh,check
from geometry import ADD,NEG
from pairs import A


def verify(limits):
    # Posebej preverimo število dvojnih premic v modelu Hillove kape.
    diff=Counter(ADD[x][NEG[y]] for x in A for y in A if x!=y)
    h=max(diff.values())
    check(h==20)
    cap=[729]*46
    for a in range(46):
        if a>h:cap[a]=104-2*a
        if a in limits:cap[a]=min(cap[a],limits[a])
    data=json.loads(Path(__file__).with_name('vrnitev7.json').read_text('ascii'))
    q=729
    L=364
    thresholds={}
    for d,w,prices in data:
        check(type(d)==type(w)==int and d==103-len(thresholds) and 0<w<=q-d)
        check(len(prices)==6 and prices[-1]==0 and all(type(v)==int for v in prices))
        r,s,t,u,p,_=prices
        count=0
        peak=None
        for a,b,c in profiles(d,45):
            v,g=vh((a,b,c))
            base=r*(L*v-d*(q-d)//2)+s*(L*g-d*(q-d*d))
            for x in range(min(cap[a],w)+1):
                for y in range(max(0,w-x-cap[c]),min(cap[b],w-x)+1):
                    z=w-x-y
                    # Prva dva mešana momenta, s poravnanimi nivoji.
                    mixed=3*(a*x+b*y+c*z)-d*w
                    triple=3*((a*a+2*b*c)*x+(b*b+2*a*c)*y+(c*c+2*a*b)*z)-d*d*w
                    value=(base+t*(L*vh((x,y,z))[0]-w*(q-w)//2)
                           +u*(L*mixed+d*w)+p*(L*triple+d*d*w))
                    check(value<0,(d,w,(a,b,c),(x,y,z),value))
                    count+=1
                    if peak is None or value>peak:peak=value
        check(count>0)
        thresholds[d]=2*d+w
        print('Dvojnih',d,'enojnih manj kot',w,'možnosti',count,'maksimum',peak)
    check(min(thresholds)==92)
    bound=103
    start=225
    for d,n in thresholds.items():
        check(d==bound)
        start=max(start,n)
        bound-=1
        print('Pri velikosti vsaj',start,'je v F3^7 dvojnih premic v vsaki smeri največ',bound)
    return thresholds


if __name__=='__main__':
    # Skupni pregled v odboji.py pridobi iste meje iz vrnitev.py.
    verify(dict(enumerate((25,9,6,4,3,2,1,0),38)))
