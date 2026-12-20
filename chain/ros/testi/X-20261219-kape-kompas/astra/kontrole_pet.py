"""Abstraktni primer na 14 točkah in preskus obeh poti overjanja."""
import sys
from pathlib import Path
from itertools import combinations as C
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pet import check,model,proof,plain,guided


def fourteen():
    U=range(14)
    edges={(0,1),(0,2),(0,3),(0,4),(1,5),(1,6),(1,7),(2,5),(2,8),
           (2,9),(3,6),(3,8),(3,10),(4,7),(4,10),(4,11),(5,10),
           (5,11),(6,9),(6,11),(7,8),(7,9),(8,11),(9,10),(12,13)}
    triples={(0,6,13),(0,10,12),(1,3,13),(1,4,12),(2,10,13),(2,11,12),
             (3,9,12),(4,8,13),(5,8,12),(5,9,13),(6,7,12),(7,11,13)}
    N=[{v for p in edges if u in p for v in p if v!=u} for u in U]
    check(max(map(len,N))==4)
    check(all(not N[i]&N[j] for i,j in edges))
    check(all(len(set(p)&set(q))<2 for p,q in C(triples,2)))
    for p in triples:
        check(not edges.intersection(C(p,2)))
        check(sum(bool(N[i]&N[j]) for i,j in C(p,2))<=1)
    count=0
    for b in C(U,5):
        check(edges.intersection(C(b,2)) or triples.intersection(C(b,3)))
        count+=1
    # Sestavimo celotno resničnostno prireditev, vključno s predponami.
    row=lambda i,j:[v in N[i] for v in U if v not in (i,j)]
    val=[False]+[p in edges for p in C(U,2)]+[p in triples for p in C(U,3)]
    val.extend(bool(N[i]&N[j]) for i,j in C(U,2))
    for i,j in C(U,2):
        a,b=row(i,j),row(j,i)
        check(a>=b)
        val.extend(a[:k]==b[:k] for k in range(1,len(a)+1))
    for clause in model(14,4):
        check(any(val[abs(x)]==(x>0) for x in clause))
    print('14 oglišč, abstraktni vzorec pokrije vseh',count,'peteric.')
    # Prve štiri zaporedne izmenične vsote prisilijo afino premico.
    path=[0,6,7,11,2]
    sums=[13,12,13,12]
    for i,s in enumerate(sums):
        u,v=path[i:i+2]
        check(tuple(sorted((u,v,s))) in triples and N[u]&N[v])
    check(7 not in N[0] and 13 in N[12])
    print('Vsili enaki razliki 0−7 in 7−2 (oznake oglišč) ter nasprotujoči si povezavi.')


def reject(f):
    try:f()
    except (ValueError,RuntimeError,StopIteration):return
    raise ValueError('sprejet pokvarjen dokaz')


def verify():
    fourteen()
    reject(lambda:plain(2,bytes([0,0])))
    reject(lambda:guided(3,bytes([0,0]),bytes([1,2])))
    reject(lambda:guided(4,bytes([0,0]),bytes([2,2,2])))
    print('Zavrnjeni prazna trditev brez dokaza, napačna posledica in napačna resolucija.')
    for d in (0,1,2,3,4):
        data=proof(d)
        n=plain(d,data,10000 if d>=3 else None)
        print('Brez namigov, stopnja',d,'členov',10000 if n is None else n,flush=True)


if __name__=='__main__':verify()
