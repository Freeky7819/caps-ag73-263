"""Izločitev profilov pri 103 in 104. Vhodi in razcep v DVE.md."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from prag43 import V,N,S,P,vec,dot,combinations,product,check,fixed,matrices,cen,m,json,geometry
from dopolni import coefficients
from collections import Counter
from prag102 import forms
def row(t,X,cs,rich):
    a,b,c=t
    x,y,z=X
    E,L=coefficients(t,'full',X,cs)
    sp=min(x)<=9
    if a<45:E.append(121*cen(x)-40*a)
    if a==43:
        restored=(18,18,9) if sp else (15,15,15)
        same=any(r-k==2 for r,k in zip(restored,x))
        E.extend([121*int(same and sp)-19,121*int(same and not sp)-21])
    if rich and sum(n%3!=0 for n in t)>=2:
        U=fixed(t,X)[-1]
        L+=U
        if a==43:E.append(U[0]-81*4)
        if a==44:E.append(U[0])
    return E,L

def centers():
    # Preveri identiteto o vseh enojnih in dvojnih izbrisih neposredno v modelu.
    from stars import A,N
    g=0
    for p in P:g=A[g][p]
    check(g==0)
    sec=Counter(N[A[x][y]] for x,y in combinations(P,2))
    for x in P:
        check(N[A[g][N[x]]]==x and sec[x]==0)
    for x,y in combinations(P,2):
        c=N[A[x][y]]
        check(c not in P and sec[c]-1==4)
    print('Težišča po 1 in 2 izbrisih, notranje sekante pri 44 in 43',0,4)

def keyx(x,d):
    a=x[(x[1]-x[2])%3:] + x[:(x[1]-x[2])%3]
    return (0,*sorted(a)) if d==0 else (1,a[0],a[d],a[-d])
def bins():
    U=[u for u in V if u<N[u]]
    cols={x:[dot(vec(u),vec(x)) for u in U] for x in V}
    rows=[tuple(sum(cols[x][j]==i for x in P) for i in range(3)) for j in range(len(U))]
    hist=set()
    for x,y in combinations(P,2):
        codes=[]
        for i,p,q in zip(rows,cols[x],cols[y]):
            t=list(i)
            t[p]-=1
            t[q]-=1
            codes.append([keyx(t,r) for r in range(3)])
        for w in S:
            h=Counter(a[d] for a,d in zip(codes,cols[w]))
            hist.add(tuple(sorted(h.items())))
    return sorted(hist)

SPECIAL=(43,34,27)

def base(t,rich):
    cs=[u for u in product(range(3),repeat=3) if dot(u,t)==1]
    for X in matrices(t,set(m.profiles(sum(t),41))):
        if t[0]==44 and sum(t)==103:
            x,y,z=X
            # STO_ENA §1 pri 101 se prenese z dvema izbrisoma zunaj unije.
            if any(x[i]==18 and x[i]+y[j]+z[(-i-j)%3]==41
                   for i,j in product(range(3),repeat=2)):continue
        E,L=row(t,X,cs,rich)
        yield X,E,L

def branches():
    hist=bins()
    check(len(hist)==4)
    B=[]
    for X,E,L in base(SPECIAL,True):
        d=fixed(SPECIAL,X)[0]
        y=X[1]
        q=[121*int((34-y[(y[1]-y[2])%3])%3==l) for l in (1,2)]
        B.append((keyx(X[0],d),E,L,q,d,min(X[0])<=9))
    yield 'zero',[(E,L) for v,E,L,q,d,sp in B if not d]
    yield '19',[(E+[121*int(bool(d))-81,121*int(not d and sp)-19],L) for v,E,L,q,d,sp in B]
    for j,H in enumerate(hist):
        for f in sorted(forms(5)) if j==0 else [()]:
            Z=dict(H)
            K=[(E+[121*int(v==k)-h for k,h in H]+[b-c for b,c in zip(q,f)],L)
               for v,E,L,q,d,sp in B if v in Z]
            yield str((j,*f)),K

def verify(key,bank,w):
    check(all(type(z)==int for z in w))
    count=0
    worst=None
    for e,l in bank:
        if not count:
            check(all(z>=0 for z in w[len(e):]))
            ne=len(e)
        check(len(e)==ne and len(e)+len(l)==len(w))
        r=sum(z*h for z,h in zip(w,e+l))
        check(r<0,(key,r))
        worst=r if not count else max(worst,r)
        count+=1
    check(count>0 or w==[])
    print(key,count,worst,flush=True)
    return count

def run():
    m.regime(False)
    geometry()
    centers()
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    total=0
    passed=set()
    for p,rich,w in data['weights']:
        t=tuple(p)
        check(t not in passed and t!=SPECIAL and type(rich)==bool)
        check(sum(t) in (103,104) and t in m.profiles(sum(t),45) and t[0]>=43 and t[1]<=40)
        total+=verify(t,((E,L) for X,E,L in base(t,rich)),w)
        passed.add(t)
    for k,bank in branches():
        total+=verify(k,bank,data['last'].pop(k))
    check(not data['last'])
    passed.add(SPECIAL)
    print('Vseh celoštevilskih preizkusov',total)
    for n in (103,104):
        left=[p for p in m.profiles(n,45) if (p[0]<43 or p[1]<=40) and p not in passed]
        a=sorted({x for x,y,z in left})
        print(n,'možni maksimumi od 43', [x for x in a if x>=43])
        if n==104:
            check(max(a)==42)
            print('Oddaljena 104-kapa, največji rez do',max(a))
        else:
            check(44 not in a)
            print('Pri 103 in 45 preostale velikosti drugega sloja',sorted(y for x,y,z in left if x==45))

if __name__=='__main__':run()
