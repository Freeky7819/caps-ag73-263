"""Odstranitev nekritičnih parov pri N=262. Vhodi v NEKRIT262.md."""
from pathlib import Path
import sys
import json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from vrh263 import m,check,branch
import center262

P=m.profiles(262,112)


def previous(C):
    B={p for p in P if p[1]>=102}|{p for p in C if p[0]>=104}
    B.update(((103,101,58),(102,101,59),(103,100,59)))
    check(len(B)==118)
    return B


def target(t):
    a,b,c=t
    return (a>=106 and b>=95) or (a==105 and b>=96)


def verify():
    C=center262.verify()
    blocked=previous(C)
    T=sorted([p for p in P if p not in blocked and target(p)],reverse=True)
    data=json.loads((ROOT/'nekrit262.json').read_text('ascii'))
    check(len(T)==len(data)==11 and center262.SKIP in T and not set(T)&set(C))
    out=[]
    for t,r in zip(T,data,strict=True):
        check(tuple(r[0])==t and r[1:4]==['M','A',2] and r[7] is None)
        out.append(branch(r,blocked))
        blocked.add(t)
    print('Dodatnih izločitev',len(out),'mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    check(not any(target(t) and t not in blocked for t in P))
    for k in (105,106):
        print('Pri prvem nivoju vsaj',k,'je v poljubni smeri drugi velik do',
              max(t[1] for t in P if t[0]>=k and t not in blocked))


if __name__=='__main__':
    verify()
