"""Sedemnajstice pri enem izbrisu iz 45-kape."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lice18 import transforms
from spomin import auto,injections,setup,shift,full,bits
from stars import A,N,P,V
from meja import check
from itertools import combinations
from time import monotonic
from concurrent.futures import ProcessPoolExecutor
import json

from sedemnajst import classes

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
        need=max(bmin,60-H.bit_count())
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

def cases(Z):
    # Vsa mesta z največ eno predstavitvijo. Izbris p odpre med
    # enojnimi le tista, kjer je isti p nastopil kot prvi seštevanec.
    f=t=0
    for y in Z:
        b=shift[y]
        t|=f&b
        f|=b
    base=243-f.bit_count()
    if base<3 or t.bit_count()>223:return
    ones=f^t
    if base>=20:
        for p in P:
            yield p,(full^f)|sum(1<<A[p][y] for y in Z if (ones>>A[p][y])&1)
        return
    need=20-base
    # Vrednost slovarja je maska novih prostih mest.
    got={}
    for y in Z:
        v=ones&shift[y]
        sub=A[N[y]]
        while v:
            bit=v&-v
            p=sub[bit.bit_length()-1]
            got[p]=got.get(p,0)|bit
            v-=bit
    for p,r in got.items():
        if r.bit_count()>=need:yield p,(full^f)|r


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
            for p,H in cases(Z):
                passed+=1
                largest=max(largest,H.bit_count())
                rows=[shift[x]^(1<<A[p][x]) for x in V]
                n,l,h=back(Z,H,rows,20,17)
                nodes+=n;leaves+=l;peak=max(peak,h)
    res=[X.hex(),frames,passed,nodes,leaves,peak,largest]
    print('44',idx,res,round(monotonic()-start,1),flush=True)
    return res

def inspect(workers):
    X=classes()
    G=auto()
    order=sorted(range(len(X)),key=lambda i:(len(list(transforms(X[i],X[i]))),i))
    with ProcessPoolExecutor(workers,initializer=init,initargs=(G,)) as pool:
        out=list(pool.map(scan,((i,X[i],G) for i in order)))
    return sorted(out)


def summarize(results):
    data=json.loads(Path(__file__).with_name('izbris17.json').read_text('ascii'))
    check(results==data and len(results)==143)
    stats=[sum(c) for c in list(zip(*results))[1:5]]
    peak=max(t[5] for t in results)
    check(peak<=23)
    limit=min(len(bytes.fromhex(t[0])) for t in results)-1
    check(limit==16)
    print('Lege, prvi filter, vozlišča, zrcalni listi',stats)
    print('Prosta mesta na začetku do',max(t[6] for t in results),'na listih do',peak)
    print('Ob 44 v NC104 imata oba sosednja sloja največji 4-rez do',limit)
    return limit


def narrow(limit):
    from itertools import product
    from zid import support
    from prag43 import matrices,geometry,dot,cen
    from dopolni import coefficients
    from meja import regime
    regime(False)
    geometry()
    check(limit==16)
    allowed=set(support())-{(45,39,20),(45,38,21),(45,37,22)}
    data=json.loads(Path(__file__).with_name('meja38.json').read_text('ascii'))
    for t,count,peak,w in data:
        t=tuple(t)
        check(t in allowed and t[0]==44)
        cs=[u for u in product(range(3),repeat=3) if dot(u,t)==1]
        vals=[]
        for X in matrices(t,allowed):
            x,y,z=X
            if max(y+z)>limit:continue
            for r in range(3):
                lines=[(x[i],y[(i+r)%3],z[(i-r)%3]) for i in range(3)]
                if max(map(sum,lines))>=44 and any(sum(q)<44 and max(q)>limit for q in lines):break
            else:
                E,L=coefficients(t,'full',X,cs)
                E.append(121*cen(x)-40*t[0])
                if not vals:
                    check(len(w)==len(E)+len(L) and all(type(v)==int for v in w))
                    check(min(w[len(E):])>=0)
                vals.append(sum(i*j for i,j in zip(E+L,w)))
        check(len(vals)==count and max(vals)==peak<0)
        print(t,'matrik',len(vals),'maksimum',max(vals))
        allowed.remove(t)
    upper=max(b for a,b,c in allowed if a==44)
    check(upper==38)
    print('NC104 ob 44-rezu, drugi rez največ',upper)


if __name__=='__main__':
    narrow(summarize(inspect(int(sys.argv[1]) if len(sys.argv)>1 else 1)))
