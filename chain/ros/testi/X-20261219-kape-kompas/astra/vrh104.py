"""Pri 262 izloči a=104 in pomožni profil 103,100,59. Glej VRH104.md."""
from pathlib import Path
import sys
import json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from vrh107 import check,P,price,gap,earlier,quadbound,center262


def previous(C):
    B={p for p in P if p[1]>=102}|{p for p in C if p[0]>=105}
    B.update(((104,101,57),(103,101,58),(102,101,59),(104,100,58)))
    check(len(B)==114)
    return B


def verify():
    C=center262.verify()
    check(quadbound(6)==486)
    data=json.loads((ROOT/'vrh104.json').read_text('ascii'))
    B=previous(C)
    W=(103,100,59)
    check(W in C and W not in B)
    sides={(W,k,l) for k in ('M','B') for l in ('M','B0','D')}
    tasks=set()
    for b in (99,98,97):
        a,c=104,158-b
        t=(a,b,c)
        check(t in C and t not in B)
        for tag in ([None] if b==99 else range(-1,5)):tasks.add((t,tag))
        if b>=98:
            sides.add((t,'M','M'))
            if b==99:sides.add((t,'M','B0'))
    aux=data['aux']
    prices=data['prices']
    check(len(prices)==len(tasks) and {(tuple(t),g) for t,l,g,mode,*_ in prices if mode=='all'}==tasks)
    check(len(aux)==len(sides) and {(tuple(r[0]),r[1],r[2]) for r in aux if r[3]==2 and r[6:8]==[0,None]}==sides)
    out=[earlier.branch(row,B) for row in aux if tuple(row[0])==W]
    for b in (99,98,97):
        t=(104,b,158-b)
        for row in aux:
            if tuple(row[0])==t:out.append(earlier.branch(row,B))
        for row in prices:
            if tuple(row[0])!=t:continue
            bad=B.copy()
            if b==97 and row[2] in (2,4):bad.add(W)
            out.append(price(row,bad))
        B.add(t)
    left=[t for t in C if t not in B|{W}]
    print('Vrh 104 in dodatna',W,'vej',len(out),'mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    print('Ob VRH105 še',len(left),'možnosti za prvo smer')
    print(left)
    print('Največji prvi člen na seznamu',max(p[0] for p in left))


if __name__=='__main__':
    verify()
