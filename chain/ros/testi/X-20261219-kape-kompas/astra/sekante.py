"""Preizkus sekant pri oddaljenih 103-kapah. Matematični vhodi v SEKANTE.md."""
import sys
from functools import lru_cache
import json
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
from collections import Counter
from pathlib import Path
from math import comb

sys.path.insert(0,str(Path(__file__).resolve().parent))
from stars import A,N,V,P,S,E,matrix
from tipi41 import ABC,records,DELTA,orbit,allhist
from meja import check,vh
from spomin import auto


def sets(Z):
    # Če je tudi nasprotje x v kapi, je x-y prepovedan v srednjem sloju.
    T=[0]*243
    for i,x in enumerate(Z):
        for y in Z:T[A[x][N[y]]]|=1<<i
    D=[T[i]|T[N[i]] for i in V if i<N[i]]
    return T,D


@lru_cache(None)
def group():
    G=[]
    for g in auto():
        check(list(g)==matrix([g[e] for e in E]))
        for y in P:
            shift=A[y][N[g[P[0]]]]
            Y={x:A[shift][g[x]] for x in P}
            if set(Y.values())==set(P):
                G.append(Y)
                break
    check(len(G)==720)
    return G


def orbits(k):
    G=group()
    seen=set()
    for c in combinations(sorted(P),k):
        if c in seen:continue
        seen.update(tuple(sorted(g[x] for x in c)) for g in G)
        yield sorted(set(P)-set(c))


def rawlist():
    raw=records()
    yield from (bytes.fromhex(z) for z in ABC)
    yield from (raw[j:j+41] for j in range(0,len(raw),41))
    for x in DELTA:yield [v for v in DELTA if v!=x]
    shapes=orbit()
    X=shapes[0]
    for Y in shapes:
        remaining=set(range(81))-{N[A[x][y]] for x in X for y in Y}
        for z in sorted(remaining):
            yield list(X)+[81+y for y in Y]+[162+z]


def close(Z):
    F=[[] for i in V]
    for x,y in combinations(Z,2):F[N[A[x][y]]].append((x,y))
    check(not any(F[x] for x in Z))
    free=set(V)-set(Z)-{x for x in V if F[x]}
    for w in ([None] if len(free)==4 else Z):
        H=free|{x for x in V if len(F[x])==1 and w in F[x][0]}
        for t in combinations(H,4+int(w!=None)):
            B=(set(Z)-{w})|set(t)
            if all(N[A[x][y]] not in B for x in t for y in B if x!=y):return 41-int(w!=None)
    return 0


def invariant(Z):
    T,_=sets(Z)
    f=Counter(N[A[x][y]] for x,y in combinations(Z,2))
    t={x:{y:100*T[A[x][N[y]]].bit_count()+f[N[A[x][y]]] for y in Z} for x in Z}
    g={x:tuple(sorted(v.values())) for x,v in t.items()}
    return tuple(sorted(g.values())),(Z,t,g)
def same(X,Y):
    Z,t,g=X
    W,u,h=Y
    # Slikamo afino bazo in preverimo vse točke na nastali mreži.
    pool={x:[y for y in W if g[x]==h[y]] for x in Z}
    def extend(F,x):
        d=A[x][N[F[0]]]
        return F+[A[v][s] for s in (d,N[d]) for v in F]
    F=[]
    stages=[]
    for i in range(6):
        x=min((v for v in Z if v not in F),key=lambda v:len(pool[v]))
        F=[x] if not i else extend(F,x)
        stages.append((x,[(j,v) for j,v in enumerate(F) if v in t]))
    def walk(i,G):
        if i==6:return len(set(G))==243 and {G[j] for j,v in stages[-1][1]}==set(W)
        x,loc=stages[i]
        for y in pool[x]:
            if y in G or any(t[x][stages[k][0]]!=u[y][G[0 if not k else 3**(k-1)]] for k in range(i)):continue
            R=[y] if not i else extend(G,y)
            if all(h.get(R[j])==g[v] for j,v in loc) and walk(i+1,R):return True
        return False
    return walk(0,[])


def lift(Z):
    for w in Z:
        X=set(Z)-{w}
        H=set(V)-X-{N[A[x][y]] for x,y in combinations(X,2)}
        for t in combinations(H,5):
            B=X|set(t)
            if all(N[A[x][y]] not in B for x in t for y in B if x!=y):
                S=set(V)-{A[x][N[y]] for x in B for y in B}
                return X,B,S


def jpair(Z,r,F=None):
    a=len(Z)
    T,D=sets(Z)
    if F is not None:
        D=[T[x]|T[N[x]] for x in F if x<N[x] and N[x] in F]
        T=[T[x] for x in F]
    # k šteje pare zunaj S, m je dovoljena izguba v X.
    result=Counter()
    def dfs(s,k,U):
        M=min(20+max(41,a)-r,103-2*r)
        m=min(M,83+2*k+2*int(a==40)-2*r,11+k+max(41,a)-r)
        if s.bit_count()<=m:
            Q=[z&~s for z in T if z and (z|s).bit_count()<=m]
            h=sum(z==0 for z in Q)
            def step(j,V,b):
                w=j
                for i,v in enumerate(V):
                    if j+len(V)-i<=w:break
                    x=b|v
                    w=max(w,step(j+1,[q for q in V[i+1:] if (q|x).bit_count()<=m],x))
                return w
            J=step(h,sorted([v for v in Q if v],key=int.bit_count),s)
            result[k,m]=max(J,result[k,m])
        for i,v in enumerate(U):
            m=min(M,83+2*(k+len(U)-i)+2*int(a==40)-2*r,11+k+len(U)-i+max(41,a)-r)
            if s.bit_count()>m:return
            w=s|v
            if w.bit_count()<=m:dfs(w,k+1,[q for q in U[i+1:] if (q|w).bit_count()<=m])
    dfs(0,0,sorted([x for x in D if x],key=int.bit_count))
    return dict(result)


def capcrit(Z,P,S,k,b):
    blocks=[sum(1<<A[x][s] for x in Z) for s in S]
    base=sum(1<<x for x in V if x not in P)
    seen=set()
    def dfs(i,z,h):
        if h.bit_count()<b:return
        if not z:
            seen.add(h)
            return
        for j in range(i,len(blocks)-z+1):dfs(j+1,z-1,h&~blocks[j])
    dfs(0,k,base)
    return seen


def maxloss(D,r,a):
    M=min(103-2*r,a+20-r)
    h=D.count(0)
    # Za k nepraznih mask velja d <= k+h+a-r
    def lim(k):
        return min(M,k+h+a-r)
    best=-1
    def walk(s,k,U):
        nonlocal best
        if s.bit_count()<=lim(k):best=max(best,lim(k))
        for i,v in enumerate(U):
            m=lim(k+len(U)-i)
            if m<=best or m<s.bit_count():return
            w=s|v
            if w.bit_count()<=m:
                walk(w,k+1,[q for q in U[i+1:] if (q|w).bit_count()<=m])
    walk(0,0,sorted([v for v in D if v and v.bit_count()<=M],key=int.bit_count))
    return best


def seeds(D,r,a,d):
    k=max(0,r-a+d-D.count(0))
    def walk(k,s,U):
        if not k:
            yield s
            return
        for i,v in enumerate(U):
            if len(U)-i<k:return
            w=s|v
            yield from walk(k-1,w,[z for z in U[i+1:] if (z|w).bit_count()<=d])
    return set(walk(k,0,sorted([x for x in D if x and x.bit_count()<=d],key=int.bit_count)))


def pools(Z,r):
    a=len(Z)
    T,D=sets(Z)
    # U vsebuje vse maske, ki jih lahko še dodamo do meje d.
    def visit(t,U):
        if len(U)<c:return
        if t in seen:return
        seen.add(t)
        free=[x for x in U if not T[x]&~t]
        if t.bit_count()==d and len(free)>=c and sum(x<N[x] and N[x] in free for x in free)>=r-a+t.bit_count():
            yield t,free
        for z in set(T[x] for x in U if T[x]&~t):
            w=t|z
            up=[x for x in U if (w|T[x]).bit_count()<=d]
            if len(up)>=c and sum(x<N[x] and N[x] in up for x in up)>=r-a+d:
                yield from visit(w,up)
    M=maxloss(D,r,a)

    for d in range(M,-1,-1):
        c=max(103-2*a,2*(r-a+d))
        seen=set()
        U=[x for x in V if x and T[x].bit_count()<=d]
        for t in seeds(D,r,a,d):
            yield from visit(t,[x for x in U if (T[x]|t).bit_count()<=d])


def finish(Z,r,t,F,Ban):
    a=len(Z)
    d=t.bit_count()
    lo=max(103-2*a,2*(r-a+d))
    # Q so še neodločene točke, B je maska še prostih mest.
    def choose(C,Q,B):
        nmax=len(C)+len(Q)
        if nmax<lo or nmax+B.bit_count()<103-a:return False
        if len(C)>=lo and len(C)+B.bit_count()>=103-a and sum(x<N[x] and N[x] in C for x in C)>=r-a+d:
            return True
        if not Q:return False
        v=Q[-1]
        bad={N[A[v][x]] for x in C}
        return choose(C+[v],[x for x in Q[:-1] if x not in bad],B&~Ban[v]) or choose(C,Q[:-1],B)
    return choose([],F,(1<<243)-1)


def row(r,d,u,v):
    m=103-2*r
    w=m-u-v
    x,y,z=r-d+w,r-d+v,2*d+u
    if y>x or x>40 or z>45 or (z>40 and d>10) or (z>42 and d>5):return
    f,h=vh((x,y,z))
    R=[364*f-103*313,364*h-103*(729-103**2),364*vh((u,v,w))[1]-m*(729-m*m)]
    for i,j in [(0,1),(0,2),(1,0),(1,1),(2,0),(2,1),(3,0),(1,2),(0,3)]:
        R.append(364*comb(d,i)*comb(u,j)-[0,121,40,13][i+j]*comb(r,i)*comb(m,j))
    return R


def moments(r,W):
    check(len(W)==12 and all(type(w)==int for w in W) and min(W[-2:])>=0)
    vals=[]
    for d in range(23):
        for u in range(104-2*r):
            for v in range(104-2*r-u):
                X=row(r,d,u,v)
                if X:vals.append(sum(x*w for x,w in zip(X,W)))
    print('r',r,'lokalnih profilov',len(vals),'maksimum',max(vals),flush=True)
    check(max(vals)<0)


def test(job):
    Z,r,kind=job
    a=len(Z)
    if kind==0:
        Ban=[sum(1<<A[x][y] for y in Z) for x in V]
        n=0
        for t,F in pools(Z,r):
            check(not finish(Z,r,t,F,Ban))
            n+=1
        return (0,a,n)
    # P0 je dopolnitev vsega Z ali Z brez ene točke.
    X,P0,S0=lift(Z) if kind==40 else (Z,set(P),set(S))
    check(len(X)==kind and len(P0)==45 and len(set(Z)-P0)==a-kind)
    check(len(S0)==22 and {N[x] for x in S0}==S0)
    check(all(N[A[x][y]] not in P0 for x,y in combinations(P0,2)))
    check(all(N[A[x][y]] not in S0 for x,y in combinations(S0,2)))
    T,_=sets(list(X))
    check({x for x in V if not T[x]}==S0)
    check(all(A[x][N[y]] not in S0 for x in P0 for y in P0))
    check(2*len(P0)+len(S0)==112)
    e=a-kind
    lim=jpair(list(X),r)
    # Za j izjem v C potrebujemo vsaj b izjem v B.
    seen=0
    for j in range(max(lim.values()),-1,-1):
        if all(j>n or m+j+2*e<=19 for (k,m),n in lim.items()):continue
        b=20-e-j
        size=103-2*a-j
        check(b>0 and 0<=size<=22)
        for h in capcrit(Z,P0,S0,size,b):
            seen+=1
            allow={x for x in V if x and x not in S0 and
                   (h&~sum(1<<A[x][y] for y in Z)).bit_count()>=b}
            check(max(jpair(list(X),r,allow).values())<j,(Z,r,j))
    return (kind,max(lim.values()),seen)


def examine(R,jobs):
    H={}
    counts=Counter()
    for Z in rawlist():
        check(len(set(Z))==len(Z)==41)
        k=close(Z)
        counts[k]+=1
        if k!=41:
            s,q=invariant(Z)
            L=H.setdefault((k,s),[])
            if not any(same(x,q) for x in L):L.append(q)
    other=[(DELTA,R,0)]+[(z,R,k) for (k,s),L in H.items() for z,t,g in L]
    print('Dodatni zapisi',dict(counts),'ločeno z Δ',len(other),flush=True)
    check(counts=={41:32980,40:1285,0:329} and len(other)==23)
    for Z,r,k in other+[(P,R,45)]:
        cnt=Counter(N[A[x][y]] for x,y in combinations(Z,2))
        check(len(set(Z))==len(Z) and not set(cnt).intersection(Z))
        check(max(cnt.values())<=(5 if len(Z)==45 else 10))
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        hist=Counter(pool.map(test,other))
        print('Izjeme',sorted(hist.items()),flush=True)
        for k in range(5):
            work=[(z,R,45-k) for z in orbits(k)]
            hist=Counter(pool.map(test,work))
            print('Izbrisi',k,'pregledanih',len(work),sorted(hist.items()),flush=True)


def verify(jobs):
    cert=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    R=min(map(int,cert))
    check(33<=R<=43)
    for r in range(R,52):moments(r,cert[str(r)])
    check(len(allhist())==44)
    examine(R,jobs)
    print('Ob vhodih SEKANTE.md je pri oddaljeni 103- ali 104-kapi r(p) <=',R-1)


if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
