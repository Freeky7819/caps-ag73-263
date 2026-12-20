"""Lokalni in skupni odčitki ob eni izjemi. Samo standardna knjižnica."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import json

R = Path(__file__).resolve().parent
C = json.loads((R/'isti_objekt.json').read_text('utf8'))
K = json.loads((R/'skupna101.json').read_text('utf8'))


def check(ok):
    if not ok:
        raise ValueError('Neskladje s certifikatom')


def space(n):
    return list(product(range(3), repeat=n))


def third(x,y):
    return tuple((-a-b)%3 for a,b in zip(x,y))


def neg(x):
    return tuple(-a%3 for a in x)


def dirs(n):
    return [x for x in space(n) if x<neg(x)]


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))%3


V = space(6)
A = {V[i] for i in C['A']}
Q = space(3)


def cap(X):
    return all(third(x,y) not in X for x,y in combinations(X,2))


def mapping(basis):
    check(len(basis)==3 and all(0<=i<729 for i in basis))
    p = {x:tuple(dot(x,V[i]) for i in basis) for x in V}
    check(len(set(p.values()))==27)
    return p


def isolate():
    left = set(V)
    for basis in K['isolation']:
        p = mapping(basis)
        a = Counter(p[x] for x in A)
        left = {x for x in left if a[p[x]]>int(x in A)}
    check(not left)
    print('Projekcij za izolacijo',len(K['isolation']),'pokritih mest',len(V)-len(left))
    # Po štetju urejenih neodvisnih trojic in neodvisnih parov.
    spaces = (729-1)*(729-3)*(729-9)//((27-1)*(27-3)*(27-9))
    check(spaces==33880)
    for r in range(4,7):
        lines = (3**r-1)//2
        check(lines-1>3*12 and 3**(r-1)>12)
    check(2*12*(3**3-1)<3**6-1)
    print('3D prostorov normal',spaces,'vsaka stopnja 4,5,6 izpolnjuje strogi oceni')


def secants():
    num = Counter(third(x,z) for x,z in combinations(A,2))
    check(num[(0,)*6]==56)
    check(all(num[y]==10 for y in V if any(y) and y not in A))
    check(all(num[y]==0 for y in A))
    print('Sekant pri 0',num[(0,)*6],', pri vsaki od 616 drugih zunanjih točk',10)


def projective_pair():
    # Hiperravninski presežki morajo dati projekciji dveh različnih točk.
    y = V[C['y']]
    S = [(x,z) for x,z in combinations(sorted(A),2) if third(x,z)==y]
    check(len(S)==10 and y not in A)
    for m in C['models']:
        D = {V[i] for i in m['D']}
        check(D<=A and len(D)==12 and cap((A-D)|{y}))
        T = D.copy()
        for x,z in S:
            T.remove(x if x in T else z)
        pair = [third(z,neg(y)) for z in T]
        check(len(pair)==2 and pair[0]!=pair[1] and pair[0]!=neg(pair[1]))
        cnt = Counter()
        for u in dirs(6):
            def hit(x):
                return dot(u,x)==dot(u,y)
            k = sum(map(hit,D))-sum(hit(x) for x,z in S)
            check(k==sum(dot(u,a)==0 for a in pair))
            cnt[k]+=1
        check(cnt=={0:162,1:162,2:40})
        print('Model',m['row'],'smeri s presežkom 0,1,2',*(cnt[i] for i in range(3)))
    forms = space(2)
    patterns = {tuple(sorted(int(dot(a,u)==0)+int(dot(b,u)==0) for u in dirs(2)))
                for a in forms for b in forms}
    check(patterns=={(2,2,2,2),(1,1,1,2),(0,0,0,2),(0,0,1,1)})
    print('Vzorcev na šopu',len(patterns),'ravnina brez dvojk bi imela 26/4 enic')


def capacity():
    m = K['capacity']
    p = mapping(m['basis'])
    y = V[m['y']]
    D = {V[i] for i in m['D']}
    check(y not in A and len(D)==12 and D<=A and cap((A-D)|{y}))
    r = tuple(m['r'])
    s = third(r,p[y])
    check(r!=s)
    h = Counter(p[x] for x in (A-D)|{y})
    h[r]+=1
    h[s]-=1
    check([h[z] for z in Q]==m['counts'] and sum(h.values())==101)
    check(min(h[z] for z in Q)>=0 and max(h.values())<=9)
    a = Counter(p[x] for x in A)
    d = {z:a[z]+int(z==p[y])-h[z] for z in Q}
    check(d[r]==-1 and d[s]==1 and sorted(d.values())==[-1]+[0]*13+[1]*13)
    # Osi skozi r imajo poleg r po natanko eno enico.
    check(all(d[third(r,w)]+d[w]==1 for w in Q if w!=r))
    sec = [(x,z) for x,z in combinations(sorted(A),2) if third(x,z)==y]
    check(len(sec)==10)
    # V vseh 13 dvodimenzionalnih projekcijah skonstruiramo pravo kapo.
    ok = 0
    for v in dirs(3):
        def cell(z):
            return min(tuple((i+c*j)%3 for i,j in zip(z,v)) for c in range(3))
        pid = {x:cell(p[x]) for x in V}
        quota = Counter()
        for z in Q:
            quota[cell(z)]+=d[z]
        check(len(quota)==9 and min(quota.values())>=0)
        for t in product(*sec):
            left = quota.copy()
            left.subtract(pid[x] for x in t)
            if min(left.values())>=0:
                break
        else:
            raise ValueError('Šop nima priče')
        E = set(t)
        for x in sorted(A-E):
            if left[pid[x]]>0:
                E.add(x)
                left[pid[x]]-=1
        X = (A-E)|{y}
        check(len(X)==101 and cap(X))
        target = Counter()
        for z in Q:
            target[cell(z)]+=h[z]
        check(Counter(pid[x] for x in X)==+target)
        ok+=1
    check(ok==13)
    print('Celoštevilska projekcija, dejanskih prič za šope',ok,
          'v vlaknu',r,'potrebnih',h[r],'na voljo',a[r]+int(r==p[y]))


if __name__=='__main__':
    check(len(A)==112 and cap(A))
    isolate()
    secants()
    projective_pair()
    capacity()
