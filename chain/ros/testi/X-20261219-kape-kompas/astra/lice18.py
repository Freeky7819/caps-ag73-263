"""Vse 18-kape v F3^4, brez zunanjega seznama. Glej LICE.md."""
from collections import Counter
from itertools import combinations
from functools import lru_cache

from stars import A, N, check
from meja import critical, profiles

D=range(81)

def norm(X):
    return min(bytes(sorted(A[N[x]][y] for y in X)) for x in X)

def small():
    def extend(X,avail):
        if len(X)>=7:
            check(len(X)<=9)
            F[len(X)].add(norm(X))
        while len(avail)>=max(1,7-len(X)):
            x=min(avail)
            avail.remove(x)
            extend(X+(x,),avail-{N[A[x][y]] for y in X})
    F={7:set(),8:set(),9:set()}
    extend((0,),set(range(1,27)))
    return F

def orbits(pool):
    # Za pokritje zadošča celo podgrupa GL(3,3).
    def images(j):
        a,b,c=j%3,j//3%3,j//9
        return (b+3*c+9*a,b+3*a+9*c,(-a)%3+3*b+9*c,(a+b)%3+3*b+9*c)
    maps=[bytes(row) for row in zip(*(images(j) for j in range(27)))]
    for m in maps:check(len(set(m))==27)
    left=pool.copy()
    while left:
        x=min(left)
        yield x
        left.remove(x)
        todo=[x]
        for y in todo:
            for m in maps:
                z=norm([m[i] for i in y])
                check(z in pool)
                if z in left:
                    left.remove(z)
                    todo.append(z)

def raw():
    F=small()
    U={j:list(orbits(F[j])) for j in (8,9)}
    check([len(U[8]),len(U[9])]==[3,1])
    for s,t,r in critical(18,9,4,profiles(18,9)):
        check(s in U and t in F and 0<=r<=3)
        for x in U[s]:
            for y in sorted(F[t]):
                u=set(range(27))-{N[A[a][b]] for a in x for b in y}
                for z in combinations(sorted(u),r):
                    if r==3 and N[A[z[0]][z[1]]]==z[2]:continue
                    yield bytes(x)+bytes(27+a for a in y)+bytes(54+a for a in z)

def sig(X):
    return tuple(sorted(Counter(N[A[x][y]] for x,y in combinations(X,2)).values()))

def transforms(X,Y):
    # Izberi afini okvir po redkosti lokalnih podpisov.
    def info(X):
        c=Counter(N[A[x][y]] for x,y in combinations(X,2))
        d=Counter(A[x][N[y]] for x in X for y in X)
        e={(x,y):(c[N[A[x][y]]],d[A[x][N[y]]]) for x in X for y in X}
        return e,{x:tuple(sorted(e[x,y] for y in X)) for x in X}
    e,a=info(X)
    f,b=info(Y)
    u=Counter(a.values())
    x=min(X,key=lambda x:u[a[x]])
    fr=[x]
    M=[0]
    while len(M)<81:
        cand=[z for z in X if A[z][N[x]] not in M]
        def code(z):
            return a[z],tuple(e[z,p] for p in fr)
        t=Counter(map(code,cand))
        z=min(cand,key=lambda z:t[code(z)])
        fr.append(z)
        v=A[z][N[x]]
        M+=[A[v][q] for q in M]+[A[N[v]][q] for q in M]
    back=[M.index(j) for j in range(81)]
    indices=[back[A[z][N[x]]] for z in X]
    def visit(col,span):
        if len(col)==5:
            if all(A[col[0]][span[i]] in Y for i in indices):
                yield bytes(span[j] for j in back)
            return
        z=fr[len(col)]
        for y in Y:
            if a[z]!=b[y] or any(e[z,p]!=f[y,q] for p,q in zip(fr,col)):continue
            if len(col)==0:yield from visit([y],[0])
            else:
                v=A[y][N[col[0]]]
                if v not in span:
                    yield from visit(col+[y],span+[A[v][q] for q in span]+[A[N[v]][q] for q in span])
    yield from visit([],[])

@lru_cache(None)
def classes():
    T={}
    for x in raw():
        opts=T.setdefault(tuple(sig(x)),[])
        if not any(next(transforms(x,y),None) for y in opts):
            opts.append(x)
    return sum(T.values(),[])
