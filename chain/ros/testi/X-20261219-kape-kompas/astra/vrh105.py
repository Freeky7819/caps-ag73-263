"""Pri N=262 odstrani a=105 in en dodatni profil. Glej VRH105.md."""
from pathlib import Path
import sys
import json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from vrh107 import check,P,price,gap,earlier,quadbound,center262


def previous(C):
    B={p for p in P if p[1]>=102}|{p for p in C if p[0]>=106}
    B.update(((105,101,56),(104,101,57)))
    check(len(B)==107)
    return B


def verify():
    C=center262.verify()
    check(quadbound(6)==486 and quadbound(5)==162)
    data=json.loads((ROOT/'vrh105.json').read_text('ascii'))
    B=previous(C)
    old={(103,101,58),(102,101,59)}
    W=(104,100,58)
    check(old<set(C) and W in C)
    tasks=set()
    sides=set()
    for b in (100,99,98,97):
        a,c=105,157-b
        t=(a,b,c)
        check(t in C)
        for tag in ([None] if b==100 else range(-1,5)):tasks.add((t,tag))
        if b>=98:
            for exc in range(1+int(b>=99)):
                if not gap(224-a-b+exc,c):sides.add((t,'B0' if exc else 'M'))
    check(gap(224-W[0]-W[1],W[2]))
    sides.update(((W,'D'),(W,'B0')))
    aux=data['aux']
    prices=data['prices']
    check(len(prices)==len(tasks) and {(tuple(t),g) for t,l,g,mode,*_ in prices if mode=='all'}==tasks)
    check(len(aux)==len(sides) and {(tuple(r[0]),r[2]) for r in aux if r[1]=='M' and r[3]==2 and r[6:8]==[0,None]}==sides)
    out=[]
    for b in (100,99,98,97):
        t=(105,b,157-b)
        if b==98:
            for row in aux:
                if tuple(row[0])==W:out.append(earlier.branch(row,B|old))
        for row in aux:
            if tuple(row[0])==t:out.append(earlier.branch(row,B))
        for row in prices:
            if tuple(row[0])!=t:continue
            bad=B.copy()
            if b<=98 and row[-1]:bad|=old
            if b==97 and row[2]==4:bad.add(W)
            out.append(price(row,bad))
        B.add(t)
    left=[t for t in C if t not in B|old|{W}]
    print('Vrh 105 in dodatna',W,'vej',len(out),'mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    print('Ob MESANI101 še',len(left),'možnosti za prvo smer')
    print(left)
    print('Največji prvi člen na seznamu',max(p[0] for p in left))


if __name__=='__main__':
    verify()
