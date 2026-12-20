"""Trikotnikov prosti grafi brez neodvisne šesterice, s pogojem na sosednje peterice."""
from itertools import combinations, product
from functools import lru_cache
import json
from collections import Counter
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from meja import check

def bits(m):
    while m:
        u=m&-m
        yield u.bit_length()-1
        m-=u


def sets(g):
    def extend(avail,mask):
        yield mask
        while avail:
            u=avail&-avail
            avail-=u
            yield from extend(avail&~g[u.bit_length()-1],mask|u)
    return list(extend((1<<len(g))-1,0))


def same(g,h):
    # Eksplicitno prirejanje. Ob uspehu je preslikava izomorfizem.
    n=len(g)
    def sig(G,i):
        return G[i].bit_count(),tuple(sorted(G[j].bit_count() for j in bits(G[i])))
    pool=[sum(1<<j for j in range(n) if sig(g,i)==sig(h,j)) for i in range(n)]
    def test(Q,left):
        if not left:return True
        i=min(bits(left),key=lambda j:Q[j].bit_count())
        left-=1<<i
        for j in bits(Q[i]):
            R=Q[:]
            for k in bits(left):
                R[k]&=(h[j] if g[i]>>k&1 else ~(h[j]|(1<<j)))
                if not R[k]:break
            else:
                if test(R,left):return True
        return False
    return test(pool,(1<<n)-1)


def generate(n,k):
    # Pri n=0 je graf prazen. Pri k=1 je prepovedano že eno oglišče.
    if not n:
        yield ()
        return
    if k<=1:return
    # Podane majhne zgornje meje za R(3,k) preverimo spodaj.
    if k<=5 and n>={2:3,3:6,4:9,5:14}[k]:return
    for d in range(min(n,k)):
        m=n-d-1
        for g in classify(m,k-1):
            ind=sets(g)
            options=[x for x in ind if d-1<=x.bit_count()<=k-2]
            # Preostala sosedstva morajo preprečiti neodvisno k-množico.
            @lru_cache(None)
            def good(blocked,r):
                return not any(x.bit_count()>=k-r and not x&blocked for x in ind)
            full=(1<<m)-1
            def join(cols,rows,start,unions):
                if len(cols)==d:
                    if all(x.bit_count()>=d for x in rows):
                        yield tuple(rows)+tuple(x|(1<<(n-1)) for x in cols)+(full^((1<<(n-1))-1),)
                    return
                need=ban=0
                for j,u in enumerate(rows):
                    if u.bit_count()==k-1:ban|=1<<j
                    if u.bit_count()+d-len(cols)==d:need|=1<<j
                for z in range(start,len(options)):
                    a=options[z]
                    if a&ban or need&~a:continue
                    new=[(b|a,r+1) for b,r in unions]
                    if not all(good(b,r) for b,r in reversed(new)):continue
                    vals=rows[:]
                    for j in bits(a):vals[j]|=1<<(m+len(cols))
                    yield from join(cols+[a],vals,z,unions+new)
            yield from join([],list(g),0,[(0,0)])
            good.cache_clear()


@lru_cache(None)
def classify(n,k):
    L=[]
    for g in generate(n,k):
        if not any(same(g,h) for h in L):L.append(g)
    return L


def stats(g):
    m=len(g)
    U=sets(g)
    check(max(x.bit_count() for x in U)<6)
    check(all(not g[i]&g[j] for i,r in enumerate(g) for j in bits(r)))
    F=[x for x in U if x.bit_count()==5]
    dist=[Counter((g[i]&x).bit_count() for i in range(m) if not x>>i&1) for x in F]
    return (sum(x.bit_count() for x in g)//2,len(F),min(r[1] for r in dist),max(r[1] for r in dist),
            min(r[1]+r[2] for r in dist),max(r[1]+r[2] for r in dist),
            sum(r[1] for r in dist)//2)



def certificate():
    # R(3,k) <= R(3,k-1)+k, pri k=4 še parnost (glej SEKANTE.md).
    R=3
    for k in (3,4,5):
        R+=k
        if k==4:
            check((R-1)*(k-1)%2==1)
            R-=1
        check(R=={3:6,4:9,5:14}[k])
    answer=[]
    for g in classify(17,6):
        vals=list(stats(g))
        counts=[sum(sum((g[i]&s).bit_count() for i in bits(s))==2*(d-5)
                    for w in combinations(range(17),d) for s in [sum(1<<j for j in w)]) for d in range(5,9)]
        check(counts[0]==vals[1] and counts[1]==vals[-1])
        answer.append([list(g),vals,counts])
    return answer


if __name__=='__main__':
    A=certificate()
    check(A==json.loads(Path(__file__).with_suffix('.json').read_text('ascii')))
    for g,v,c in A:print(v,c,sum(c))
    print('Grafov',len(A),'pogojno vsaj toliko različnih 48-kap',min(sum(c) for g,v,c in A))
