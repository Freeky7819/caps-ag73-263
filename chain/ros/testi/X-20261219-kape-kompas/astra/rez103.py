"""Preizkus 18-reza ob 43..45 v oddaljeni 103-kapi."""
import sys
from pathlib import Path
from collections import Counter
from itertools import combinations
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stars import A,N,V,P,S,check
from spomin import auto,injections,setup,bits,bit,shift,full
from lice18 import classes


def screen(Y,peak):
    fst=two=three=0
    for y in Y:
        b=shift[y]
        three|=two&b
        two|=fst&b
        fst|=b
    base=243-fst.bit_count()
    if base>=17:return base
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
    if base+one>=18 or (base+2*one>=19 and sum(sorted(cost.values())[-2:])+base>=19):return base
    if base+2*one+peak<19:return -1
    seen={};cnt={}
    h=two^three
    for y in Y:
        v=shift[y]&h
        sub=A[N[y]]
        while v:
            bit=v&-v
            v^=bit
            x=sub[bit.bit_length()-1]
            if cost.get(x,0)+base+one+peak<19:continue
            # Drugo krajišče mora prav tako prestati prejšnji test.
            k=bit.bit_length()-1
            prev=seen.get(k)
            if prev is None:seen[k]=x
            else:
                z=(min(x,prev),max(x,prev))
                n=cnt.get(z,0)+1
                cnt[z]=n
                if n+cost.get(x,0)+cost.get(prev,0)+base>=19:return base
    return -2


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
    if base.bit_count()>=17:yield (),base
    s=[(f^g)&x for x in q]
    l=[base|x for x in s]
    pair=[(g^h)&x for x in q]
    for i,p in enumerate(P):
        if l[i].bit_count()>=18:yield (p,),l[i]
        for j in range(i):
            v=l[i]|s[j]|(pair[i]&q[j])
            if v.bit_count()>=19:yield (p,P[j]),v


reverse=[sum(bit[A[z][N[x]]] for x in P) for z in V]

def scan_face(Y,counts):
    pool=full^sum(bit[z] for z in {N[A[x][y]] for x,y in combinations(Y,2)})
    near=[]
    for a in P:
        p=A[a][Y[0]]
        mir=sum(bit[A[p][N[x]]] for x in P)
        if all(mir&bit[y] for y in Y):
            middle=sum(bit[A[p][x]] for x in S)
            near.append((mir,middle))
    for holes,H in cases(Y):
        d=len(holes)
        cmin=17+d
        need=58+d
        extra=H.bit_count()-cmin
        if extra<0:continue
        counts[0]+=1
        holes_rows=[A[x] for x in holes]
        if extra<=1:
            lost=twice=0
            for z in bits(H):
                mask=reverse[z]
                for x in holes:mask^=bit[A[z][N[x]]]
                twice|=lost&mask
                lost|=mask
            possible=pool&~(twice if extra else lost)
            if possible.bit_count()<41-extra:continue
            if any((H&~mid).bit_count()+(possible&~mir).bit_count()<20 for mir,mid in near):
                counts[3]+=1
                continue
        def damage(b):
            q=shift[b]&H
            for row in holes_rows:q &= ~bit[row[b]]
            return q
        costs=[(b,damage(b)) for b in bits(possible if extra<=1 else pool)]
        L=[(v,m) for v,m in costs if m.bit_count()<=extra]
        if len(L)+H.bit_count()<need:continue
        counts[1]+=1
        def walk(h,l):
            counts[2]+=1
            ch=h.bit_count()
            mn=need-ch
            if len(l)<mn:return
            for mir,middle in near:
                outside=sum(not(bit[b]&mir) for b,_ in l)
                if (h&~middle).bit_count()+outside<20 or mn>outside+25+d:
                    counts[3]+=1
                    return
            zero=[]
            costly=[]
            for b,m in l:
                lost=m&h
                k=lost.bit_count()
                if not k:zero.append((b,m))
                elif k<=ch-cmin:costly.append((k,b,m))
            if len(zero)+len(costly)<mn:return
            L=zero+[(b,m) for k,b,m in sorted(costly)]
            while len(L)>=mn and len(L)>len(zero):
                b,m=L[-1]
                if len(L)>=mn+(m&h).bit_count():walk(h&~m,L)
                L.pop()
            if len(L)<mn:return
            for mir,middle in near:
                if (h&~middle).bit_count()+sum(not(bit[b]&mir) for b,_ in L)<20:return
            candidates=sum(bit[b] for b,_ in L)
            if any((candidates&~mask).bit_count()+d+25<mn for mask in reverse):
                counts[4]+=1
                return
            problem=[list(Y),holes,list(bits(h)),[v for v,_ in L]]
            print('odprto',problem,flush=True)
            raise ValueError(problem)
        walk(H,L)

def scan(job):
    idx,X,G=job
    order,tab,Y=setup(X,G)
    peak=max(Counter(A[x][N[y]] for x in X for y in X if x!=y).values())
    frames=passed=0
    counts=[0]*5
    for i,m in enumerate(injections(G),1):
        k=tab[m[1]][m[3]]
        for a,b in order:
            if tab[m[a]][m[b]]<k:break
        else:
            frames+=1
            Z=Y.translate(m+bytes(175))
            if screen(Z,peak)<0:continue
            passed+=1
            scan_face(Z,counts)
    check(i==4077216)
    out=[idx,frames,passed]+counts
    print(out,flush=True)
    return out

if __name__=='__main__':
    G=auto()
    X=classes()
    check(len(X)==20)
    order=[18,19,7,8,1,15,14,17,9,10,6,13,4,5,11,12,16,3,2,0]
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        jobs=[pool.submit(scan,(i,X[i],G)) for i in order]
        out=[f.result() for f in jobs]
    print('skupaj',list(map(sum,zip(*out))))
    print('Pri 103 in velikostih A=43..45 ter B,C do 41 je v B in C največji 4-rez do',len(X[0])-1)
