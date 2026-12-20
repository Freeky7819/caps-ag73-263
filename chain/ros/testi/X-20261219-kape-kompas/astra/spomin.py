"""Spomin med plastema. Popoln pregled za LICE.md brez zunanjih seznamov."""
import json
import sys
from pathlib import Path
from itertools import combinations
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from time import monotonic

sys.path.insert(0,str(Path(__file__).resolve().parent))
from stars import V,P,S,A,N,R,E,key,matrix,group,check
from lice18 import classes,transforms,D


def auto():
    target=key(P)
    acts=[]
    for act in group()[0]:
        rows=[act[e].bit_length()-1 for e in E]
        for j in range(1,5):
            if (1<<R[A[rows[0]][rows[j]]])!=act[1+E[j]]:
                rows[j]=N[rows[j]]
        M=matrix(rows)
        if key([M[i] for i in P])==target:acts.append(bytes(M))
        elif key([N[M[i]] for i in P])==target:acts.append(bytes(N[i] for i in M))
    G=set(acts)
    check(len(acts)==len(G)==720)
    for g in acts:
        tr=g+bytes(13)
        check(all(h.translate(tr) in G for h in acts))
    return acts


def injections(G,x=bytes([0])):
    if len(x)==81:
        yield x
        return
    seen=set(x)
    for v in V:
        if v in seen:continue
        seen.update(g[v] for g in G)
        yield from injections([g for g in G if g[v]==v],x+x.translate(A[v]+bytes(13))+x.translate(A[N[v]]+bytes(13)))


def setup(X,G):
    J=list(transforms(X,X))
    _,i,j=max((len({(g[i],g[j]) for g in J}),i,j) for i in D if i for j in D if j and R[j]!=R[i])
    basis=[i,j]
    for v in D:
        if v not in matrix(basis):basis.append(v)
    L=matrix(basis)
    back=bytes([L.index(z) for z in D]+[0]*175)
    Y=X.translate(back)
    order=sorted({(back[g[i]],back[g[j]]) for g in J}-{(1,3)})
    tab=[[-1]*243 for v in V]
    k=0
    for v in V:
        if not v:continue
        for w in V:
            if w and R[w]!=R[v] and tab[v][w]==-1:
                for g in G:tab[g[v]][g[w]]=k
                k+=1
    return order,tab,Y


def screen(Y,peak):
    fst=two=three=0
    for y in Y:
        b=shift[y]
        three|=two&b
        two|=fst&b
        fst|=b
    base=243-fst.bit_count()
    if base>=18:return base
    s=fst^two
    cost={}
    for y in Y:
        v=shift[y]&s
        if not v:continue
        sub=A[N[y]]
        while v:
            bit=v&-v
            x=sub[bit.bit_length()-1]
            v^=bit
            cost[x]=cost.get(x,0)+1
    one=max(cost.values(),default=0)
    if base+one>=19 or (base+2*one>=20 and sum(sorted(cost.values())[-2:])+base>=20):return base
    if base+2*one+peak<20:return -1
    seen={};cnt={}
    h=two^three
    for y in Y:
        v=shift[y]&h
        sub=A[N[y]]
        while v:
            bit=v&-v
            v^=bit
            x=sub[bit.bit_length()-1]
            if cost.get(x,0)+base+one+peak<20:continue
            # Drugo krajišče mora prav tako prestati prejšnji test.
            k=bit.bit_length()-1
            prev=seen.get(k)
            if prev is None:seen[k]=x
            else:
                z=(min(x,prev),max(x,prev))
                n=cnt.get(z,0)+1
                cnt[z]=n
                if n+cost.get(x,0)+cost.get(prev,0)+base>=20:return base
    return -2


full=(1<<243)-1
shift=[sum(1<<A[x][v] for x in P) for v in V]
bit=[1<<x for x in V]

def bits(x):
    while x:
        v=x&-x
        yield v.bit_length()-1
        x^=v

def cases(Y):
    # Zdaj preveri vsak izbris posebej.
    q=[]
    f=g=h=0
    for p in P:
        x=sum(bit[A[p][y]] for y in Y)
        q.append(x)
        h|=g&x
        g|=f&x
        f|=x
    base=full^f
    if base.bit_count()>=18:yield (),base
    s=[(f^g)&x for x in q]
    l=[base|x for x in s]
    pair=[(g^h)&x for x in q]
    for i,p in enumerate(P):
        if l[i].bit_count()>=19:yield (p,),l[i]
        for j in range(i):
            v=l[i]|s[j]|(pair[i]&q[j])
            if v.bit_count()>=20:yield (p,P[j]),v

def test(Y):
    bad=sum(1<<v for v in set(N[A[x][y]] for x,y in combinations(Y,2)))
    pool=list(bits(full^bad))
    # Vsi morebitni premiki zrcalne 45-kape čez Y.
    parents=[{A[c][N[x]] for x in P} for c in (A[Y[0]][x] for x in P) if all(A[c][N[y]] in P for y in Y)]
    for holes,H in cases(Y):
        delta=H.bit_count()-18-len(holes)
        if not holes:rows=shift
        elif len(holes)==1:rows=[shift[v]^bit[A[v][holes[0]]] for v in V]
        else:rows=[shift[v]^bit[A[v][holes[0]]]^bit[A[v][holes[1]]] for v in V]
        cand=[v for v in pool if (rows[v]&H).bit_count()<=delta]
        if len(cand)<min(41,59+len(holes)-H.bit_count()):continue
        check(H.bit_count()<=42)
        yield holes,H,rows,cand,parents


def close(H,rows,cand,parents,t):
    # Višek možnosti za -C lahko nadomesti primanjkljaj na strani B.
    nodes=0
    leaves=0
    def dfs(H,L):
        nonlocal nodes,leaves
        nodes+=1
        d=H.bit_count()-t
        if d==0:
            L=[b for b in L if not rows[b]&H]
        else:
            best=[[] for i in range(d+1)]
            for b in L:
                k=(rows[b]&H).bit_count()
                if k<=d:best[k].append(b)
            L=best[0]
            for k in range(1,d+1):L.extend(best[k])
        while len(L)>=41-d:
            b=L[-1]
            loss=rows[b]&H
            if not loss:
                check(any(set(L)<=par for par in parents))
                leaves+=1
                return
            if len(L)>=41-d+loss.bit_count():dfs(H^loss,L)
            L.pop()
    dfs(H,cand)
    return nodes,leaves


def scan(job):
    idx,X,G=job
    start=monotonic()
    order,tab,Y=setup(X,G)
    peak=max(Counter(A[x][N[y]] for x in X for y in X if x!=y).values())
    frames=passed=active=nodes=leaves=0
    for i,m in enumerate(injections(G),1):
        k=tab[m[1]][m[3]]
        for a,b in order:
            if tab[m[a]][m[b]]<k:break
        else:
            frames+=1
            Z=Y.translate(m+bytes(175))
            if screen(Z,peak)<0:continue
            passed+=1
            for holes,H,rows,cand,parents in test(Z):
                active+=1
                n,l=close(H,rows,cand,parents,18+len(holes))
                nodes+=n
                leaves+=l
    check(i==4077216)
    res=[X.hex(),frames,passed,active,nodes,leaves]
    print('Tip',idx,res,'čas',round(monotonic()-start,1),flush=True)
    return res


def inspect(workers):
    G=auto()
    X=classes()
    check(len(X)==20)
    order=sorted(range(len(X)),key=lambda i:(len(list(transforms(X[i],X[i]))),i))
    with ProcessPoolExecutor(workers) as pool:
        out=list(pool.map(scan,((i,X[i],G) for i in order)))
    return sorted(out)


def verify(workers):
    expected=json.loads(Path(__file__).with_name('lice.json').read_text(encoding='ascii'))
    results=inspect(workers)
    check(results==expected)
    print('Lice 18, skupaj',len(results),'tipov in',[sum(v) for v in list(zip(*results))[1:]])
    print('Če B ni v premiku -P, je |A|+|B|+|C| <=',45+41+18-1,'ob pogojih v LICE.md.')
    print('Sledi H3 ob vhodih v LICE.md.')
    return True


if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
