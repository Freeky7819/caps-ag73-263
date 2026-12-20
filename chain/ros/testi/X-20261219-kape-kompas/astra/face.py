"""Preverba omejitev ob skupnem 20-rezu v štirih razsežnostih."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stars import A,N,V,E,P0,check
from itertools import combinations,product
from collections import Counter
from functools import lru_cache

DELTA=(3,40,50,60,64,74,91,92,100,101,111,115,116,118,123,128,132,138,142,
       143,146,150,154,159,165,168,193,194,196,197,201,204,210,213,226,227,
       229,233,235,236,239,241)
D=range(81)
def vec(i):
    return tuple(i//e%3 for e in E)
def enc(x):
    return sum((a%3)*p for p,a in zip(E,x))
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))%3

def orbit():
    s=tuple(i for i in D if i and dot(vec(i),(*vec(i)[:3],-vec(i)[3]))==0)
    check(len(s)==20 and all(N[A[i][j]] not in s for i,j in combinations(s,2)))
    generators=[]
    for i in range(3):
        def swap(k):
            v=list(vec(k))
            v[i],v[i+1]=v[i+1],v[i]
            return enc(v)
        generators.append([swap(k) for k in D])
    generators.append([enc((-vec(k)[0],*vec(k)[1:])) for k in D])
    generators.append([enc((vec(k)[0]+vec(k)[1],*vec(k)[1:])) for k in D])
    found={s};todo=[s]
    for r in todo:
        for t in generators:
            u=tuple(sorted(t[i] for i in r))
            if u not in found:
                found.add(u);todo.append(u)
    return todo

def faces(X):
    check(len(set(X))==len(X) and all(N[A[i][j]] not in X for i,j in combinations(X,2)))
    for i in V:
        if i>=N[i]:continue
        w=vec(i)
        j=next(k for k in range(5) if w[k])
        rows=[[],[],[]]
        for x in X:
            v=vec(x)
            rows[dot(w,v)].append(enc(v[:j]+v[j+1:]))
        yield sorted(rows,key=len,reverse=True)

def score(face,shift,holes):
    # Koliko lukenj je mogoče po izbrisih? Že sumljivi primeri gredo v poln pregled.
    allset=(1<<81)-1
    masks=[shift[x] for x in face]
    z=allset
    for m in masks:z&=~m
    out=[z.bit_count()]
    for d in range(1,holes+1):
        best=0
        for subset in combinations(range(len(masks)),d):
            w=allset
            for i,m in enumerate(masks):
                if i not in subset:w&=~m
            best=max(best,w.bit_count())
        out.append(best)
    return out

@lru_cache(None)
def tables():
    return [[sum(1<<A[i][x] for x in Y) for i in D] for Y in orbit()]

def bound(F,s,delta):
    masks=[]
    empty=(1<<81)-1
    base=0
    for row in F:
        ms=[s[i] for i in row]
        any1=any2=any3=any4=0
        for x in ms:
            any4|=any3&x
            any3|=any2&x
            any2|=any1&x
            any1|=x
        gaps=empty^any1
        if delta:
            for x in D:
                if not (gaps>>x)&1:continue
                for y in range(x):
                    if (gaps>>y)&1:
                        z=N[A[x][y]]
                        if (gaps>>z)&1:
                            gaps^=(1<<x)|(1<<y)|(1<<z)
                            base+=2
                            break
        base+=gaps.bit_count()
        masks.append((ms,any1^any2,any2^any3,any3^any4))
    if delta:return base
    credits=[6*(m&o).bit_count()+3*(m&t).bit_count()+2*(m&r).bit_count()
             for ms,o,t,r in masks for m in ms]
    return base+sum(max(0,c-6) for c in sorted(credits,reverse=True)[:3])//6

def verify():
    from meja import fits5, DELTA as hist
    from itertools import permutations
    check(Counter(tuple(map(len,F)) for F in faces(DELTA))==hist)
    check(Counter(tuple(map(len,F)) for F in faces(P0))=={(18,18,9):55,(15,15,15):66})
    low=Counter()
    for i in V:
        if i>=N[i]:continue
        for j in range(3):
            part=[x for x in P0 if dot(vec(i),vec(x))==j]
            if len(part)==9:low.update(part)
    check(all(low[x]==11 for x in P0))
    # Ob 20-rezu poišči vse možne profile P pred brisanjem.
    allowed=[set(),set()]
    for idx,X in enumerate((P0,DELTA)):
        for t in {tuple(map(len,F)) for F in faces(X)}:
            for d in (range(4) if idx==0 else [0]):
                for ds in product(range(d+1),repeat=3):
                    if sum(ds)!=d:continue
                    x=[a-u for a,u in zip(t,ds)]
                    for y in permutations((20,16,6)):
                        # Z[-i-j] je omejen z vsakim od treh parov.
                        z=[min(max(k for k in range(21) if x[i]+y[(-i-j)%3]+k<=45
                                   and fits5((x[i],y[(-i-j)%3],k),''))
                               for i in range(3)) for j in range(3)]
                        if sum(z)>=104-42-sum(x):allowed[idx].add(t)
    print('Kandidati ob 20-rezu',list(map(sorted,allowed)),flush=True)
    for idx,X in enumerate((P0,DELTA)):
        n=mx=refined=0
        target=104-42-len(X)
        for F in faces(X):
            if tuple(map(len,F)) not in allowed[idx]:continue
            for s in tables():
                n+=1
                u=bound(F,s,idx)
                if u>=target and idx==0:
                    refined+=1
                    vals=[score(row,s,3) for row in F]
                    u=max(sum(vals[i][d[i]]-d[i] for i in range(3))
                          for d in product(range(4),repeat=3) if sum(d)<=3)
                if u>=target:raise ValueError((len(X),n,F,u))
                mx=max(mx,u)
        print(len(X),'primerov',n,'podrobneje',refined,'zgornja ocena',mx,flush=True)

if __name__=='__main__':verify()
