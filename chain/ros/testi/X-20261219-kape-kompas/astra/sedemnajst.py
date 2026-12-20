"""Sedemnajstice v štirih razsežnostih in vsote z eno 45-kapo."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lice18 import small,orbits,transforms,sig,critical,profiles
from spomin import auto,injections,setup,shift,full,bits
from stars import A,N,P,V
from meja import check
from itertools import combinations
from functools import lru_cache
from time import monotonic
from concurrent.futures import ProcessPoolExecutor
import json

@lru_cache(None)
def classes():
    F=small()
    U={j:list(orbits(F[j])) for j in (7,8,9)}
    T={}
    raw=0
    for s,t,r in critical(17,9,4,profiles(17,9)):
        check(s in U and t in F and 0<=r<=3)
        for x in U[s]:
            for y in sorted(F[t]):
                u=set(range(27))-{N[A[a][b]] for a in x for b in y}
                for z in combinations(sorted(u),r):
                    if r==3 and N[A[z[0]][z[1]]]==z[2]:continue
                    Z=bytes(x)+bytes(27+a for a in y)+bytes(54+a for a in z)
                    raw+=1
                    opts=T.setdefault(sig(Z),[])
                    if not any(next(transforms(Z,w),None) for w in opts):
                        opts.append(Z)
    print('Razvrstitev 17',raw,len(sum(T.values(),[])),flush=True)
    return sum(T.values(),[])

survive=[full^r for r in shift]

def back(Y,H,rows,minimum,bmin):
    bad=sum(1<<v for v in set(N[A[x][y]] for x,y in combinations(Y,2)))
    pool=list(bits(full^bad))
    parents=[{A[c][N[x]] for x in P} for c in (A[Y[0]][x] for x in P) if all(A[c][N[y]] in P for y in Y)]
    nodes=leaves=0
    peak=0
    def dfs(H,L):
        nonlocal nodes,leaves,peak
        nodes+=1
        e=H.bit_count()-minimum
        zero=[]
        costly=[]
        for b in L:
            loss=rows[b]&H
            if not loss:zero.append(b)
            elif loss.bit_count()<=e:costly.append((loss.bit_count(),b,loss))
        need=max(bmin,59-H.bit_count())
        if len(zero)+len(costly)<need:return
        L=zero+[b for k,b,v in sorted(costly)]
        while len(L)>=need and len(L)>len(zero):
            b=L[-1]
            dfs(H&~rows[b],L)
            L.pop()
        if len(L)>=need:
            check(any(set(L)<=par for par in parents),(Y.hex(),H,L))
            peak=max(peak,H.bit_count())
            leaves+=1
    dfs(H,pool)
    return nodes,leaves,peak

def init(G):
    global group_frames
    group_frames=list(injections(G))
    check(len(group_frames)==4077216)
def scan(job):
    idx,X,G=job
    start=monotonic()
    order,tab,Y=setup(X,G)
    frames=passed=nodes=leaves=peak=largest=0
    for m in group_frames:
        k=tab[m[1]][m[3]]
        for a,b in order:
            if tab[m[a]][m[b]]<k:break
        else:
            frames+=1
            Z=Y.translate(m+bytes(175))
            H=full
            for y in Z:H&=survive[y]
            if H.bit_count()<20:continue
            passed+=1
            largest=max(largest,H.bit_count())
            n,l,h=back(Z,H,shift,20,17)
            nodes+=n;leaves+=l;peak=max(peak,h)
    res=[X.hex(),frames,passed,nodes,leaves,peak,largest]
    print('17',idx,res,round(monotonic()-start,1),flush=True)
    return res

def inspect(workers):
    X=classes()
    G=auto()
    order=sorted(range(len(X)),key=lambda i:(len(list(transforms(X[i],X[i]))),i))
    with ProcessPoolExecutor(workers,initializer=init,initargs=(G,)) as pool:
        out=list(pool.map(scan,((i,X[i],G) for i in order)))
    return sorted(out)



def verify(workers):
    data=json.loads(Path(__file__).with_name('sedemnajst.json').read_text('ascii'))
    results=inspect(workers)
    check(results==data)
    stats=[sum(c) for c in list(zip(*results))[1:5]]
    peak=max(t[5] for t in results)
    check(peak<=42)
    print('Lega, prvi filter, vozlišča, zrcalni listi',stats)
    print('Prosta mesta na začetku do',max(t[6] for t in results),'na listih do',peak)
    print('Ob 45 v NC104 imata oba sosednja sloja največji 4-rez do',len(bytes.fromhex(results[0][0]))-1)
    return 16


if __name__=='__main__':
    verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
