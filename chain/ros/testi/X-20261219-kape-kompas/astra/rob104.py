"""Odstranitev nekritičnih parov pri N=262. Vhodi v NEKRIT262.md."""
from pathlib import Path
import sys
import json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from vrh263 import m,check,branch
import center262
from vrh107 import price,quadbound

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
    check(quadbound(6)==486 and quadbound(5)==162)
    blocked=previous(C)|{p for p in P if target(p)}
    check(len(blocked)==129)
    T={(105,95,62),(104,96,62)}
    check(T<=set(P)-blocked-set(C))
    targets={(t,g) for t in T for g in range(-1,5)}
    rows=json.loads((ROOT/'rob104.json').read_text('ascii'))
    check(len(rows)==len(targets) and {(tuple(r[0]),r[2]) for r in rows if r[3]=='all'}==targets)
    out=[]
    for t in sorted(T,reverse=True):
        for r in rows:
            if tuple(r[0])==t:out.append(price(r,blocked))
        blocked.add(t)
    print('Dodatnih izločitev',len(T),'mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    for k in (104,105):
        print('Pri prvem nivoju vsaj',k,'je v poljubni smeri drugi velik do',
              max(t[1] for t in P if t[0]>=k and t not in blocked))


if __name__=='__main__':
    verify()
