"""Posledice za razdaljo do 112-kap ob predpostavki preverjanj v dalje.py, presek.py, blizu.py in meja.py."""
import sys
from pathlib import Path
from fractions import Fraction
from math import comb
sys.path.insert(0,str(Path(__file__).resolve().parent))
from meja import profiles,vh,check,critical

def lower(n,P,f):
    v0,h0=vh(P[-1])
    V=n*(2187-n)//2-1093*v0
    H=n*(2187-n*n)-1093*h0
    def coords(p):
        v,h=vh(p)
        return v-v0,h-h0
    slope=min(Fraction(h,v) for p in P if not f(p) for v,h in [coords(p)] if v>0)
    def score(p):
        v,h=coords(p)
        return slope*v-h
    if slope*V<=H:return 0
    peak=max(score(p)/f(p) for p in P if f(p))
    check(peak>0 and all(score(p)<=peak*f(p) for p in P))
    return -((H-slope*V)//peak)

def limits():
    from razsiritev import expensive
    gaps={e:22+max(expensive(e,a,5) for a in range((e+1)//2,e+1)) for e in range(17,22)}
    return gaps

def verify():
    from utezi import bound,certificate
    prices=certificate()
    gaps=limits()
    print('Meje za luknje',gaps)
    check(max(224-e+z for e,z in gaps.items())<268)
    def required(p):
        a,b,c=p
        check(c>27)
        ceiling=max([202]+[224-e for e,gap in gaps.items() if gap>=c])
        return max(0,a+b-ceiling)
    def far(p):
        a,b,c=p
        if b<99:return False
        # Če oba reza sekata svojo 112-kapo v vsaj 84 točkah, lahko
        # po presek.py obdržimo vsaj u,v. Presežek po potrebi odrežemo.
        u,v=a-int(a<104),b-int(b<104)
        if c>=64 and ((u>=102 and v>=100) or (u>=101 and v>=101)):
            return True
        return required(p)>int(a<104)+int(b<104)
    proven=[]
    for n in range(268,273):
        allp=profiles(n,112)
        check(all(far(p) for p in critical(n,112,7,allp)))
        P=[p for p in profiles(n,105 if n==272 else 112)
           if p[1]<106 or not required(p)]
        bound(n,P,far,required,prices.pop(str(n)))
        directions=lower(n,P,lambda p:int(required(p)>0))
        total=lower(n,P,required)
        sizes=[lower(n,P,lambda p:int(p[1]>=i and far(p))) for i in range(99,103)]
        check(sizes[0]>0)
        proven.append(n)
        sizes=[max(sizes[i:]) for i in range(len(sizes))]
        distinct=sum(k*(comb(i,99)-comb(i-1,99)) for i,k in enumerate(sizes,99))
        print(n,"smeri z nedopolnljivim rezom",directions,
              "vsota razdalj vsaj",total,
              "smeri s presekom do 83 za pragove 99 do 102 vsaj",sizes,
              "različnih 99-podkap vsaj",distinct)
    check(not prices)
    print("Če ima vsaka 99-kapa v šestih razsežnostih presek vsaj 84 s kako 112-kapo,")
    print("potem pogojno a(7) <=",min(proven)-1)

if __name__=='__main__':verify()
