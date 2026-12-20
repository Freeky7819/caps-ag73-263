"""Skupna omejitev prečnih parov za velike stranske sloje."""
from pathlib import Path
import sys
import json
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sekante import (A,N,V,P,S,DELTA,check,sets,capcrit,lift,rawlist,close,
                     invariant,same,orbits,allhist)


def direct(Z,h):
    a=len(Z)
    T,_=sets(Z)
    M=a-h
    U=sorted([x for x in V if x and T[x].bit_count()<=M],key=lambda x:-T[x].bit_count())
    Ban={x:sum(1<<A[x][y] for y in Z) for x in U}
    nodes=0
    def join(t,Q,C,B):
        nonlocal nodes
        nodes+=1
        if len(C)>=103-2*a and len(C)+B.bit_count()>=103-a:return C
        for i,v in enumerate(Q):
            nmax=len(C)+len(Q)-i
            if nmax<103-2*a or nmax+B.bit_count()<103-a:return
            w=t|T[v]
            b=B&~Ban[v]
            if nmax+b.bit_count()<103-a:continue
            forbidden={N[A[v][x]] for x in C}
            q=[x for x in Q[i+1:] if x not in forbidden and (T[x]|w).bit_count()<=M]
            u=join(w,q,C+[v],b)
            if u:return u
    check(join(0,U,[],(1<<243)-1) is None)
    return nodes


def cost(X,S,m,allowed=V):
    T,_=sets(list(X))
    def walk(k,s,U):
        best=k
        for i,v in enumerate(U):
            if k+len(U)-i<=best:break
            w=s|v
            best=max(best,walk(k+1,w,[q for q in U[i+1:] if (q|w).bit_count()<=m]))
        return best
    return walk(0,0,sorted([T[x] for x in allowed if x and x not in S and T[x].bit_count()<=m],key=int.bit_count))


def possibles(Z,h,S,limits):
    T,_=sets(Z)
    a=len(Z)
    U=sorted([x for x in V if x and x not in S and T[x].bit_count()<=a-h],key=lambda x:-T[x].bit_count())
    def search(t,C,Q):
        if len(C) in limits:yield tuple(C)
        if len(C)>=max(limits) or len(C)+len(Q)<min(limits):return
        for i,v in enumerate(Q):
            bad={N[A[v][x]] for x in C}
            w=T[v]|t
            yield from search(w,C+[v],[x for x in Q[i+1:] if x not in bad and (w|T[x]).bit_count()<=a-h])
    return search(0,[],U)


def cover(R,loss,edges,t):
    E=[m for x in R for m in edges[x] if not (t&m)]
    def f(U,k):
        if not U:return True
        if not k:return False
        x=U[0]&-U[0]
        return any(f([q for q in U if not q&v],k-1) for v in [x,U[0]^x])
    return f(E,loss)



def test(job):
    Z,h,kind=job
    a=len(Z)
    if kind==0:return kind,a,direct(Z,h)
    X,P0,S0=lift(Z) if kind==40 else (Z,set(P),set(S))
    check(len(X)==kind and len(P0)==45 and len(set(Z)-P0)==a-kind)
    check(len(S0)==22 and {N[x] for x in S0}==S0)
    check(all(N[A[x][y]] not in P0 for x,y in combinations(P0,2)))
    check(all(N[A[x][y]] not in S0 for x,y in combinations(S0,2)))
    check(all(A[x][N[y]] not in S0 for x in P0 for y in P0))
    e=a-kind
    m=a-h
    J=cost(Z,S0,m)
    runs={}
    for j in range(max(0,20-m-2*e),J+1):
        need=20-e-j
        size=103-2*a-j
        check(need>0 and 0<=size<=22)
        masks=capcrit(Z,P0,S0,size,need)
        if masks:runs[j]=masks
    if not runs:return kind,J,0
    T,_=sets(Z)
    edges=[[] for x in V]
    for i,j in combinations(range(a),2):
        edges[N[A[Z[i]][Z[j]]]].append((1<<i)|(1<<j))
    outside=set(V)-P0
    ban={x:sum(1<<A[x][y] for y in Z) for x in V if x not in S0}
    count=0
    for W in possibles(Z,h,S0,runs):
        j=len(W)
        need=20-e-j
        t=0
        mask=(1<<243)-1
        for z in W:
            t|=T[z]
            mask&=~ban[z]
        loss=m-t.bit_count()
        check(loss>=0)
        for u in runs[j]:
            if (mask&u).bit_count()<need:continue
            R=[b for b in outside if mask&u&(1<<b) and sum(not (q&t) for q in edges[b])<=loss]
            for U in combinations(R,need):
                count+=1
                if all(N[A[x][y]] not in U for x,y in combinations(U,2)):
                    check(not cover(U,loss,edges,t),(Z[:4],h,U,W))
    return kind,J,count


def result(h,jobs):
    check(len(allhist())==44)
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
    other=[(DELTA,h,0)]+[(z,h,k) for (k,s),L in H.items() for z,t,g in L]
    check(counts=={41:32980,40:1285,0:329} and len(other)==23)
    out=[]
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for i in [None,0,1,2,3,4]:
            work=other if i is None else [(z,h,45-i) for z in orbits(i)]
            vals=sorted(Counter(pool.map(test,work)).items())
            out.append([[list(k),v] for k,v in vals])
            print('Skupina',i,'pregledanih',len(work),vals,flush=True)
    return out


if __name__=='__main__':
    h,rows=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    check(type(h)==int and 1<=h<=41 and result(h,int(sys.argv[1]) if len(sys.argv)>1 else 1)==rows)
    print('Ob velikosti stranskega sloja vsaj 41 je prečnih parov največ',h-1)
