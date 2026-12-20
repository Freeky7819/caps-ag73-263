"""Še štirje profili pri 262. Vhodi v STIRI103.md."""
from pathlib import Path
import sys
import json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from vrh107 import check,P,price,gap,earlier,quadbound,center262


def previous(C):
    B={p for p in P if p[1]>=102}|{p for p in C if p[0]>=104}
    B.update(((103,101,58),(102,101,59),(103,100,59)))
    check(len(B)==118)
    return B


def verify():
    C=center262.verify()
    check(quadbound(6)==486 and quadbound(5)==162)
    rows=json.loads((ROOT/'stiri103.json').read_text('ascii'))
    B=previous(C)
    T={(103,99,60),(103,98,61),(102,100,60),(102,99,61)}
    targets={(t,tag) for t in T for tag in ([None] if t[2]==60 else range(-1,5))}
    check(len(rows)==len(targets) and {(tuple(r[0]),r[2]) for r in rows if r[3]=='all'}==targets)
    check(T<=set(C)-B)
    out=[price(r,B) for r in rows]
    print('Štirje dodatni profili, vej',len(out),'mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    left=[t for t in C if t not in B|T]
    print('Ob OBA103 še',len(left),'možnosti za prvo smer')
    print(left)


if __name__=='__main__':
    verify()
