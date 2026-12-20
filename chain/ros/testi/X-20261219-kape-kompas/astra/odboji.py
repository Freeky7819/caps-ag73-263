"""Tretja faza. Predhodni računski deli do 270 so v preveri.py."""
import sys
import json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import meja
import prag43
import sedemnajst
import vrnitev
import vrnitev7
import ogledalo
from zid import support


def narrow(limit):
    meja.regime(False)
    prag43.geometry()
    profiles=set(support())
    data=json.loads(Path(__file__).with_name('meja36.json').read_text('ascii'))
    for t,w in data:
        t=tuple(t)
        meja.check(t in profiles and t[0]==45 and t[2]>=20)
        count,n,peak=prag43.prove(t,'extra',w,profiles,limit)
        print(t,'matrik',count,'maksimum',peak)
        profiles.remove(t)
    upper=max(b for a,b,c in profiles if a==45)
    print('NC104 ob 45-rezu, drugi rez največ',upper)
    meja.check(upper<=36)


def verify(workers):
    if workers<1:raise ValueError('število procesov')
    limit=sedemnajst.verify(workers)
    narrow(limit)
    limits=vrnitev.verify()
    vrnitev7.verify(limits)
    ogledalo.verify()
    print('Vsi pregledi tretje faze so uspeli.')


if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
