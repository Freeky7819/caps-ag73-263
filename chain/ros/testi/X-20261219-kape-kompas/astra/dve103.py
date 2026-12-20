"""Prečni Δ in obratna smer merila. Glej DVE.md."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stici import types, affine, sig
from face import faces, DELTA, check
from znak103 import projections, forms6
from naboj import ones
from collections import Counter
from itertools import combinations

def delta():
    bank=list(types())
    test=Counter()
    for q in faces(DELTA):
        for i,x in enumerate(q):
            if max(len(t) for j,t in enumerate(q) if i!=j)>17:continue
            for a,L,G in bank:
                if len(a)-len(x) not in range(3):continue
                for t in combinations(a,len(x)):
                    test[len(x)]+=1
                    if sig(x)==sig(t):
                        check(next(affine(t,x),None) is None)
    print('Δ, primerjave po velikostih',sorted(test.items()),'ujemanj 0')

def close():
    H=forms6()
    T=projections()
    for i,j in combinations(range(len(H)),2):
        neg=all((x+y)%3==0 for x,y in zip(H[i],H[j]))
        check(sum(z[i]==z[j]==0 for z in T)==2+9*neg)
        check(sum(z[i]==z[j]!=0 for z in T)==18-18*neg)
    bound=[]
    for q in range(5):
        u=9*11
        u2=u+2*(36*2+9*q)
        side2=9*45+2*18*(36-q)
        xy=(56*81-18*u+u2-side2)//2
        total=xy-3*(9*56-u)+9*56
        check(total==27*q-63)
        low=min((x-3)*(y-3) for x in range(10) for y in range(10-x) if max(x,y)<=9-q)
        forced=max(2 if q>=2 else 0,(-total-low-1)//(-low))
        bound.append(forced)
    print('Devet izbrisov, najmanj po q',bound)
    hs=ones()[1]
    nums=[sum(v for (a,b,c),v in h.items() if a>=43) for h in hs]
    check(len(nums)==18)
    print('Ena zunanja točka, porazdelitev',sorted(Counter(nums).items()))
    result=min(bound+nums)
    check(result>=2)
    print('Bližnja 103-kapa, število smeri s 43 ali več vsaj',result)

if __name__=='__main__':
    close()
    delta()
