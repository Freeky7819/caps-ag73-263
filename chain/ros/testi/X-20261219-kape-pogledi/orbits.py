"""Short affine orbits of four deletions. The five maps need not generate
the whole symmetry group. We explicitly cover all quadruples."""
from views import *
from stars import A,matrix
from math import comb

GENERATORS=[
    (0,1,3,27,9,203),
    (80,1,6,94,231,208),
    (185,1,9,81,220,188),
    (76,2,3,116,208,94),
    (5,3,1,81,203,9)
]

def deletions(size=4):
    m.check(size in (3,4))
    maps=[]
    for a,*basis in GENERATORS:
        Z=matrix(basis)
        m.check(len(set(Z))==243)
        T=[A[a][k] for k in Z]
        m.check({T[i] for i in P}==set(P))
        maps.append(T)
    todo=set(combinations(sorted(P),size))
    total=0
    for d in combinations(sorted(P),size):
        if d not in todo:
            continue
        todo.remove(d)
        q=[d]
        for x in q:
            for T in maps:
                r=tuple(sorted(T[k] for k in x))
                if r in todo:
                    todo.remove(r)
                    q.append(r)
        total+=len(q)
        yield tuple(sorted(set(P)-set(d)))
    m.check(not todo and total==comb(45,size))
