"""Dve prečni veliki hiperravnini s skupnim štirirazsežnim rezom."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from face import faces,P0,D,N,A,check
from lice18 import transforms,sig
from itertools import combinations,product
from collections import Counter,defaultdict
from functools import lru_cache

def row(X):
    return tuple(sorted(X))

def translate(X,t):
    return row(A[t][x] for x in X)

def canonical(Y,Z):
    return min((translate(U,N[t]),translate(V,t)) for U,V in ((Y,Z),(Z,Y)) for t in U)

def affine(X,T):
    for g in transforms(X,T):
        u=g[X[0]]
        for x in T:
            t=A[x][N[u]]
            if all(A[t][g[v]] in T for v in X):
                yield bytes(A[t][v] for v in g)

def types():
    bank=defaultdict(list)
    for F in faces(P0):
        for i,T in enumerate(F):
            if len(T)<9:continue
            Y,Z=(F[j] for j in range(3) if j!=i)
            for x,models in bank[sig(T)]:
                g=next(affine(T,x),None)
                if g is not None:break
            else:
                x=row(T)
                models=set()
                bank[sig(T)].append((x,models))
                g=bytes(D)
            models.add(canonical([g[v] for v in Y],[g[v] for v in Z]))
    for tag in bank:
        for x,models in bank[tag]:
            group=list(affine(x,x))
            yield x,sorted({canonical([g[v] for v in y],[g[v] for v in z])
                            for y,z in models for g in group}),group

def cut(bank,size):
    # Iz skupne celice odstranimo do dve točki.
    groups=defaultdict(list)
    for x,models,G in bank:
        d=len(x)-size
        if d<0 or d>2 or (len(x)==9 and d>1):continue
        for t in combinations(x,size):
            for r,choices in groups[sig(t)]:
                f=next(affine(t,r),None)
                if f is not None:break
            else:
                r=t
                choices=set()
                groups[sig(t)].append((r,choices))
                f=bytes(D)
            for y,z in models:
                choices.add(canonical([f[v] for v in y],[f[v] for v in z]))
    for tag in groups:
        for r,choices in groups[tag]:
            G=list(affine(r,r))
            yield r,sorted({canonical([g[v] for v in y],[g[v] for v in z])
                           for y,z in choices for g in G}),G

ALL=(1<<81)-1
B=[1<<i for i in D]
third=[bytes(N[A[i][j]] for j in D) for i in D]

def bits(m):
    while m:
        b=m&-m
        yield b.bit_length()-1
        m^=b

def mask(X):
    return sum(B[i] for i in X)

@lru_cache(None)
def neighbors(X):
    return [mask(third[i][x] for x in X) for i in D]

@lru_cache(None)
def room(X,Y):
    r=ALL
    L=neighbors(X)
    for y in Y:r&=~L[y]
    return r

def boxes(Y,Z,U,V):
    return [room(Z,V),room(Y,V),room(Z,U),room(Y,U)]

def adj(X,Y,Z,U,V):
    return [[None if k is None else neighbors(k) for k in row] for row in [
        [None,U,Y,X],[U,None,X,Z],[Y,X,None,V],[X,Z,V,None]]]

def sides(y,z,t):
    for i in range(0,t+1):
        for h in combinations(y,i):
            u=row(set(y)-set(h))
            if len(u)>18:continue
            for k in combinations(z,t-i):
                v=row(set(z)-set(k))
                if len(v)<=18:yield u,v

def build(X,Y,Z,U,V):
    R=boxes(Y,Z,U,V)
    T=adj(X,Y,Z,U,V)
    pts=[(i,x) for i in range(4) for x in bits(R[i])]
    L=[(j,j*81) for j in range(4)]
    B=[sum((R[j]&row[x])<<(81*j) for j,row in enumerate(T[i]) if j!=i) for i,x in pts]
    G={1<<(81*i+x):b for (i,x),b in zip(pts,B)}
    return G,sum(G)

def groups(G,m):
    co=[]
    while m:
        k=m
        c=0
        while k:
            b=k&-k
            c|=b
            k&=G[b]
        co.append(c)
        m^=c
    return co

def search(G,m,need,keep=0):
    if need==0:return keep
    T=groups(G,m)
    if len(T)<need:return
    while len(T)>=need:
        k=T.pop()
        m^=k
        while k:
            b=k&-k
            k^=b
            z=search(G,m&~G[b],need-1,keep|b)
            if z:return z

def proof(G,m,need,sol=0):
    # sol so prosta mesta v 112-kapi. Oddaljena kapa ima vsaj 20 točk zunaj.
    def walk(m,n,out,s):
        if n<=0:return s
        if n<out or m.bit_count()<n:return
        if out>0 and (m&~sol).bit_count()<out:return
        av=min(17-(s&ALL).bit_count(),(m&ALL).bit_count())
        if (m&~ALL).bit_count()+av<n:return
        if av==0:m&=~ALL
        if n==out:m&=~sol
        if len(groups(G,m))<n:return
        if len(groups(G,m&~ALL))+av<n:return
        if out>0 and len(groups(G,m&~sol))<out:return
        pool=m&~sol if out>0 else m
        if not pool:return
        b=max((1<<i for i in bits(pool)),key=lambda t:(G[t]&m).bit_count())
        r=walk(m&~(G[b]|b),n-1,out-int(not b&sol),s|b)
        if r:return r
        return walk(m^b,n,out,s)
    return walk(m,need,20 if sol else 0,0)


def exact(S):
    pts={(i,j,x) for (i,j),C in S.items() for x in C}
    return len(pts)==112 and not any(((-i-k)%3,(-j-l)%3,third[x][y]) in pts
        for (i,j,x),(k,l,y) in combinations(pts,2))


def hill(x,y,z,u,v):
    for extra in combinations(bits(room(y,z)&room(u,v)&~mask(x)),18-len(x)):
        X=x+extra
        if any(third[a][b] in X for a,b in combinations(X,2)):continue
        g,m=build(X,y,z,u,v)
        sol=search(g,m,40)
        if not sol:continue
        pos={(0,0):X,(0,1):y,(0,2):z,(1,0):u,(2,0):v}
        for i in range(4):pos[1+i//2,1+i%2]=list(bits(ALL&(sol>>(81*i))))
        if exact(pos):return sol
    raise ValueError('ni dopolnitve')


def trials(x,L,G):
    series=[]
    D42=[]
    for i,(y,z) in enumerate(L):
        full=len(x)+len(y)+len(z)
        for d in range(full-43+1):
            for a,b in sides(y,z,d):
                series.append((i,a,b))
        for a,b in sides(y,z,full-42):
            if max(len(a),len(b))<=17:D42.append((i,a,b))
    ids=[canonical(a,b) for i,a,b in series]
    seen=set()
    jobs=[]
    for k,(i,a,b) in enumerate(series):
        if ids[k] in seen:continue
        seen.update(canonical([g[t] for t in a],[g[t] for t in b]) for g in G)
        jobs.append((i,a,b))
    return jobs,D42

def batch(entry):
    idx,x,L,Q,R=entry
    near={}
    for i,j in product(range(len(L)),repeat=2):
        if len(x)>=16 and i!=j:near[i,j]=hill(x,*L[i],*L[j])
    n=fast=aligned=0
    for i,y,z in Q:
        for j,u,v in R:
            n+=1
            need=103-sum(map(len,[x,y,z,u,v]))
            T=boxes(y,z,u,v)
            if sum(min(17,t.bit_count()) for t in T)<need:
                fast+=1
                continue
            sol=near.get((i,j),0)
            if sol:aligned+=1
            g,m=build(x,y,z,u,v)
            r=proof(g,m,need,sol)
            if r:
                print('OSTANE',idx,x,(i,y,z),(j,u,v),need,[list(bits((r>>(81*h))&ALL)) for h in range(4)],flush=True)
                raise ValueError(idx)
    print('končano',idx,len(x),len(Q),len(R),n,fast,aligned,flush=True)
    return n,fast,aligned


def run(w):
    from concurrent.futures import ProcessPoolExecutor
    bank=list(types())
    jobs=[]
    for s in (18,17,16,15,14,13,9,8):
        W=list(cut(bank,s))
        print('prerez',s,len(W),'razredov',Counter(len(L) for x,L,G in W),flush=True)
        for t,(x,L,G) in enumerate(W):
            Q,R=trials(x,L,G)
            check(len(Q)>0)
            if s!=13:print('velikost',s,t,len(Q),len(R),flush=True)
            for idx in range(0,len(Q),max(1,50000//len(R))):
                jobs.append(((s,t,idx),x,L,Q[idx:idx+max(1,50000//len(R))],R))
    with ProcessPoolExecutor(w) as pool:
        out=list(pool.map(batch,jobs))
    print('Skupaj',list(map(sum,zip(*out))))
    print('Pri izbranem rezu od 43 so vsi prečni do',42-1,'ob ločeni izključitvi Δ in 43+43.')

if __name__=='__main__':run(int(sys.argv[1]))
