"""Neposredne kontrole in uporaba praga 105 v PARI.md."""
import sys
import json
from pathlib import Path
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
import ogledalo,vrnitev7,odboji
from geometry import ADD,NEG,ALL,check
from pairs import A
from overi import witness
from kontrole import reject


def verify():
    # Posledica že preverjenih overi.py in dopolni.py.
    _,c,d=witness()
    check(2*len(A)+c==236 and d==10)
    bad=[a+b for a in range(113) for b in range(a+1) if b<105 or a+b<224-d]
    t=237-max(bad)
    print('Ob dopolnitvi 105 je pri 237 najmanjši rez vsaj',t,
          'in pri 236 prepoznava do',t-2)
    for line in Path(__file__).with_name('razredi.txt').read_text('ascii').splitlines():
        n,y,k,*s=map(int,line.split())
        if n!=103:continue
        X=set(A)-set(s)|{y}
        for v in (0,1,25,244):
            Y={ADD[v][x] for x in X}
            p,r,f=ogledalo.classify(Y)
            check(p==v and r==46 and f==ogledalo.phase(Y,p))
            for q in (p,ADD[p][1],ADD[p][7]):
                check(ogledalo.phase(Y,q)==243*(len(Y)-len(Y&{NEG[ADD[q][x]] for x in Y})))
        diff=Counter(ADD[a][NEG[b]] for a in X for b in X if a!=b)
        check(max(diff.values())<=37)
        for v in ALL:
            if not v:continue
            u=NEG[v]
            check(diff[v]==sum(NEG[ADD[u][NEG[x]]] in X for x in X))
    print('18 razredov v štirih legah, faza s tremi središči in dvojni odboji v vseh smereh.')
    real=json.loads
    def empty(s):
        data=real(s)
        data[0][2]=[0]*6
        return data
    with patch.object(json,'loads',empty):
        reject(lambda:vrnitev7.verify(dict(enumerate((25,9,6,4,3,2,1,0),38))))
    with redirect_stdout(StringIO()), patch.object(json,'loads',lambda text:real(text)[:-1]):
        reject(lambda:odboji.narrow(16))
    print('Zavrnjena ničelna cena za 103 dvojna mesta in manjkajoč profil pri 45.')


if __name__=='__main__':verify()
