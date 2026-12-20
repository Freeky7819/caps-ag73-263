"""Skupni 19-rez. Neodvisna izvedba geometrijskega koraka iz iis:2612.01418."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from face import A,N,E,V,D,enc,vec,dot,faces,orbit,check
from stars import P,R,group,key

def nines():
    def extend(X,avail):
        if len(X)==9:
            yield X
            return
        while len(avail)>=9-len(X):
            x=min(avail)
            avail.remove(x)
            yield from extend(X+(x,),avail-{N[A[x][y]] for y in X})
    F=list(extend((0,),set(range(1,27))))
    pairs=0
    shifts=[[sum(1<<A[x][y] for y in Y) for x in range(27)] for Y in F]
    for X in F:
        for s in shifts:
            gaps=(1<<27)-1
            for x in X:gaps&=~s[x]
            if gaps:
                check(gaps.bit_count()==2)
                pairs+=1
    print(len(F),'devetk in',pairs,'parov, vsak z dvema mestoma',flush=True)

def representatives():
    # Dejanske simetrije P do premika. Preveri vsako posebej.
    maps=[]
    target=key(P)
    for act in group()[0]:
        rows=[act[e].bit_length()-1 for e in E]
        # act je projektivni zapis. Iz e1+ei preberi relativne predznake.
        for j in range(1,5):
            if (1<<R[A[rows[0]][rows[j]]])!=act[1+E[j]]:
                rows[j]=N[rows[j]]
        from stars import matrix
        M=matrix(rows)
        if key([M[i] for i in P])==target:maps.append(rows)
        elif key([N[M[i]] for i in P])==target:maps.append(rows)
    seen=set()
    for i,F in zip((i for i in V if i<N[i]),faces(P)):
        if i not in seen:
            for rows in maps:
                seen.add(R[enc(dot(vec(i),vec(v)) for v in rows)])
            yield F
    check(len(seen)==121)

def verify():
    nines()
    # Do translacije je vsak 20-rez v orbit() po klasifikaciji 20-kap.
    shapes=orbit()
    reps=list(representatives())
    peak=[0,0]
    for F in reps:
        for Y in shapes:
            shifts=[sum(1<<A[x][y] for y in Y) for row in F for x in row]
            # Odstranjena točka iz Y je ista v vseh treh vrsticah.
            for y in Y:
                k=0
                total=bonus=0
                for row in F:
                    one=two=0
                    ms=[]
                    for x in row:
                        m=shifts[k]^(1<<A[x][y])
                        k+=1
                        two|=one&m
                        one|=m
                        ms.append(m)
                    total+=81-one.bit_count()
                    single=one^two
                    if single:
                        bonus=max(bonus,max((m&single).bit_count() for m in ms))
                peak[0]=max(peak[0],total)
                peak[1]=max(peak[1],total+bonus)
    check(peak[0]<20 and peak[1]<21)
    print(len(reps),'smeri,',len(shapes),'oblik, za 45 in 44 največ',peak)

if __name__=='__main__':verify()
