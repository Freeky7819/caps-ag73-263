"""Neposredne kontrole dveh vrst mask in negativni preskus uteži."""
import sys
from itertools import combinations
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sekante import sets,seeds,capcrit,jpair,moments,check,V,A,N,P,S
from kontrole import reject,shear


def direct(X):
    T,D=sets(X)
    for z in V:
        check(T[z]==sum(1<<j for j,x in enumerate(X) if A[x][N[z]] in X))
    H=sorted([z for z in V if z<N[z] and z not in S],key=lambda z:T[z].bit_count())[:6]
    F=H+[N[z] for z in H]
    R=35
    e=int(len(X)==40)
    seen=0
    bounds=jpair(X,R,F)
    for n in range(len(F)+1):
        for C in combinations(F,n):
            k=sum(z in C and N[z] in C for z in H)
            d=len(set(X)&{A[x][c] for x in X for c in C})
            m=min(103-2*R,len(X)+e+20-R,len(X)+e+11+k-R,83+2*k+2*e-2*R)
            if d<=m:check(bounds[k,m]>=n)
            seen+=1
    return seen


def masks():
    Q=list(S[:10])
    for n in range(1,len(Q)+1):
        wanted=set()
        for F in combinations(Q,n):
            B=set(V)-set(P)-{A[x][z] for x in P[:40] for z in F}
            if len(B)>=10:wanted.add(sum(1<<x for x in B))
        check(capcrit(P[:40],P,Q,n,10)==wanted)
    D=[0,3,7,5,5,18,33,12,99,128,255,1,1]
    for d in range(9):
        L=set()
        for U in combinations([x for x in D if x],max(0,39-41+d-1)):
            w=0
            for v in U:w|=v
            if w.bit_count()<=d:L.add(w)
        check(seeds(D,39,41,d)==L)
    print('Vseh 1023 nepraznih izbir iz desetih smernih vektorjev in devet mej za maske parov se ujema.')


if __name__=='__main__':
    shear()
    masks()
    print('Neposrednih primerjav z jpair vključno z nedopustnimi podmnožicami',sum(direct(P[:a]) for a in range(40,46)))
    reject(lambda:moments(35,[0]*12))
    reject(lambda:moments(35,[0]*11+[-1]))
    print('Zavrnjena ničelni vektor in napačen predznak.')
