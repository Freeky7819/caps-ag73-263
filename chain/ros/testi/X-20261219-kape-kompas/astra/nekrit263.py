"""Nekritične smeri pri 263, če ni večje kritične od E."""
from pathlib import Path
import sys
import json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from vrh263 import v,check,m,branch


def target(t):
    a,b,c=t
    return a>=107 or (a>=103 and b>=95) or (a>=102 and b>=96)


def verify():
    bad=v.banned(v.E)
    data=json.loads((ROOT/'nekrit263.json').read_text('ascii'))
    allp=m.profiles(263,112)
    C=set(m.critical(263,112,7,allp))
    P=[t for t in allp if target(t) and t not in C]
    req={(t,k,'A',None) for t in P for k in (('M',) if t[0]>=104 else ('M','B'))}
    check(len(req)==len(data) and req=={(tuple(t),k,l,j) for t,k,l,_,_,_,_,j,_,_ in data})
    out=[branch(row,bad) for row in data]
    print('Nekritičnih profilov',len(P),'vej',len(data),'mrež',sum(n for n,v0 in out),
          'maksimum',max(v0 for n,v0 in out))
    left=[t for t in allp if t not in bad and t not in P]
    print('Ob vhodih NEKRIT263 pri prvi E je največji sloj velik največ',max(t[0] for t in left))
    print('Največji drugi sloj pri danem prvem a>=102',
          sorted({a:max(y for x,y,z in left if x==a) for a,b,c in left if a>=102}.items()))


if __name__=='__main__':
    verify()
