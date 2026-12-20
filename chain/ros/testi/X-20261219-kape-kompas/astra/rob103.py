"""Združljivost dveh smeri s 43 ali več točkami v oddaljeni 103-kapi."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from meja import layer,fits5,check
from itertools import product,permutations
from collections import defaultdict,Counter
from functools import lru_cache


@lru_cache(None)
def lines(t):
    return [q for p in layer(5,t,'full') for q in set(permutations(p)) if max(q[1:])<=17]


def valid(triples):
    sizes=sorted([(sum(x),max(x)) for x in triples],reverse=True)
    (a,_),(b,y),(_,z)=sizes
    return (a<=45 and b<=41 and (a<43 or (b<=40 and max(y,z)<=17))
            and all(fits5(x,'') for x in triples))


def grid():
    out=defaultdict(set)
    for a,d in product(range(43,46),repeat=2):
        for (i,j,k),(l,m,n) in product(lines(a),lines(d)):
            if i!=l:continue
            for b in range((104-a)//2,41):
                for e in range((104-d)//2,41):
                    for x in range(18):
                        y=b-m-x
                        z=e-j-x
                        w=103-a-b-n-z
                        if not (0<=y<=17 and 0<=z<=17 and 0<=w<=17):continue
                        if not valid([(i,x,w),(j,y,n),(k,m,z)]):continue
                        if not valid([(i,y,z),(j,m,w),(k,x,n)]):continue
                        out[a,b,d,e].add(i)
    return out


def score103(histogram):
    """Argument je preslikava padajočih trojic v pogostosti vseh 364 smeri."""
    check(sum(histogram.values())==364)
    value=0
    for (a,b,c),n in histogram.items():
        check(a+b+c==103 and 45>=a>=b>=c>=0 and type(n)==int and n>=0)
        if b>=42 or (a>=43 and b>=41):value+=6*n
        if (a,b,c)==(45,40,18):value+=n
    return value


def control():
    from tipi41 import allhist,T
    from stars import A,N,S,P,V
    from itertools import combinations
    for X in (S,P):
        sec=Counter(N[A[x][y]] for x,y in combinations(X,2))
        check(all(sec[i]==(0 if i in X else 5 if X==P else 11 if i==0 else 1) for i in V))
    print('Notranje sekante pri P in S preverjene.')
    minimum=min(sum(c for k,c in zip(T,h) if k[0]>=18) for h in allhist())
    check(minimum>0)
    print('Pri 41 število smeri z vsaj 18 točkami doseže najmanj',minimum)
    from geometry import P as normals,DOT,enc
    for name in ['izjema103','stik103','energija103','energija103_44_40','energija103_43_40',
                 'energija103_42_41','energija103_42_40']:
        lines=Path(__file__).with_name(name+'.txt').read_text('ascii').splitlines()
        points={enc(tuple(map(int,x))) for x in lines}
        check(len(points)==103)
        hist=Counter()
        for u in normals:
            h=Counter(DOT[u][i] for i in points)
            hist[tuple(sorted((h[j] for j in range(3)),reverse=True))]+=1
        val=score103(hist)
        check(val>=6)
        print(name,'rezultat',val,'smeri (45,40,18)',hist[45,40,18])


if __name__=='__main__':
    G=grid()
    for a in range(43,46):
        for d in range(a,46):
            pairs=[(b+e,b,e,sorted(v)) for (u,b,t,e),v in G.items() if u==a and d==t]
            print('Velikosti prvih rezov',a,d,'vsota drugih največ',max(pairs)[0])
    check(all(G[a,b,d,e]==G[d,e,a,b] for a,b,d,e in list(G)))
    for (a,b,d,e),v in G.items():
        if d==45:check(b+e<=118-a)
        if a==d==44 and b+e>=77:check(v=={18})
    control()
