"""Stiki na dvojicah 40,40 in 40,39. Glej STIK40.md."""
import sys
import json
from itertools import product
from pathlib import Path
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
import meja as m
from dopolni import layouts,coefficients
from meja import check
from forma102 import profiles
R=range(3)
P=(40,40,22)
Q=(40,39,23)
DOUBLE=(P,Q)

def support(branch):
    return {p for p in m.profiles(102,42) if p[1]<=40
        and (branch=='all' or (p[0]-p[1])%3==0)
        and (branch!='rank1' or p[0]%3!=2)}

def views(X):
    yield X
    for j in R:yield tuple((X[0][i],X[1][(i+j)%3],X[2][(i-j)%3]) for i in R)

@lru_cache(None)
def forms(t):
    return tuple(u for u in product(R,repeat=3) if sum(a*b for a,b in zip(u,t))%3==1)

def price(t,X,branch):
    E,L=coefficients(t,'',X,forms(t))
    check(len(E)==7 and len(L)==18)
    if branch!='all':
        v=[(a[1]-a[2])%3 for a in X]
        check(t==P and sum(v)%3==0)
        qs=[]
        for i,B in enumerate(X):
            c=v[i]
            a=B[c]
            n=t[i]
            H=121*a-40*n
            T=363*(a*(a-1)//2)-39*(n*(n-1)//2)-(n-1)*H
            U,W=X[(i+1)%3],X[(i+2)%3]
            J=121*sum(U[j]*W[(-j-c)%3] for j in R)-40*sum(U)*sum(W)
            L.extend([H,81-H,T,(n//2)*(81-H)-T,J,min(sum(U),sum(W))*(81-H)-J])
            qs.append((n-a)%3)
        for i,j,k in product(R,repeat=3):
            if i+j+k:L.append(162-121*((i*qs[0]+j*qs[1]+k*qs[2])%3))
    return E+L

def rows(t,branch):
    A=support(branch)
    if t==Q:A.remove(P)
    check(t in A)
    for X in layouts(t,'',A):
        pieces=list(views(X))
        sorts=[sorted(Y,key=sum,reverse=True) for Y in pieces]
        heads=[tuple(map(sum,Y)) for Y in sorts]
        check(heads[0]==t)
        if sum(p[0]>=41 for p in heads)>1:continue
        if branch=='rank1':check(sum(p[0]%3==0 for p in heads)==1)
        n=sum(p in DOUBLE for p in heads)
        sh=[i for i in range(4) if heads[i]==t]
        size=len(sh)
        if t==Q or branch=='rank1':check(size<=3)
        hits=hits17=contacts=contacts17=0
        for a in R:
            for b in R:
                if X[a][b]<16:continue
                h=[a,*((b-j*a)%3 for j in R)]
                m40=[i for i in range(4) if heads[i] in DOUBLE and sum(pieces[i][h[i]])==40]
                k=len(m40)
                hits+=k*(k-1)//2
                if X[a][b]>=17:hits17+=k*(k-1)//2
                if 0 in m40:
                    contacts+=k-1
                    if X[a][b]>=17:contacts17+=k-1
        Y=price(t,X,branch)
        V=Y.copy()
        for i in sh[1:]:
            W=price(t,sorts[i],branch)
            V=[a+b for a,b in zip(V,W,strict=True)]
        if t==P:
            for i in sh:
                a,b,c=sorts[i]
                W=price(t,(b,a,c),branch)
                V=[u+w for u,w in zip(V,W,strict=True)]
        r=1-121*sum(p[0]>=41 for p in heads)
        Y.append(r)
        V.append(size*r)
        for k,b in enumerate(t):
            if t==P and b==40:
                V.append(0)
                continue
            D=size*b*(102-b)
            for i in sh:
                for j in sh:
                    if i==j:continue
                    a=pieces[i].index(sorts[i][k])
                    c=pieces[j].index(sorts[j][k])
                    if i==0:rel=X[a][(c+(j-1)*a)%3]
                    elif j==0:rel=X[c][(a+(i-1)*c)%3]
                    else:
                        p=((a-c)*(j-i))%3
                        rel=X[p][(a+(i-1)*p)%3]
                    D+=121*(102*rel-b*b)
            V.append(D)
        yield X,Y,V,(size,n-1,hits,hits17,contacts,contacts17)

def special(X,patterns):
    # Za vsako dvojico smeri P preberemo vse štiri preseke velikih slojev.
    lines=[]
    for i,Y in enumerate(views(X)):
        if sorted(map(sum,Y),reverse=True)!=list(P):continue
        L=[j for j in R if sum(Y[j])==40]
        lines.append((i,L))
    from itertools import combinations
    for (i,u),(j,v) in combinations(lines,2):
        B=[[0]*2 for _ in range(2)]
        for a,b in product(R,repeat=2):
            h=[a,*((b-k*a)%3 for k in R)]
            if h[i] in u and h[j] in v:
                B[u.index(h[i])][v.index(h[j])]=X[a][b]
        if max((B[a][b],max(B[a][1-b],B[1-a][b]),min(B[a][1-b],B[1-a][b]),B[1-a][1-b])
               for a,b in product(range(2),repeat=2)) in patterns:return True
    return False

def dot(a,b):return sum(u*w for u,w in zip(a,b,strict=True))

def costs(row,n=7):
    name,h,scale,w=row
    check(all(type(q)==int for q in [h,scale,*w]) and h>0 and scale>0 and min(w[n:])>=0)
    return name,h,scale,w

def base(row):
    name,h,scale,w=costs(row,2)
    check(name=='base' and h>=1000)
    vals=[]
    for p in support('all'):
        v=m.entries(p,6,'')+[1-364*(p[0]>=41)]
        vals.append(1000*dot(w,v)+scale*(h-364000*(p in DOUBLE)))
    check(max(vals)<0)
    print('Število smeri P ali Q po osnovnih momentih vsaj',1+h//1000,'maksimum',max(vals))

def test(args):
    record,extra=args
    t,branch,count,cert=record
    t=tuple(t)
    price_list=list(map(costs,cert))
    names=['wide','hit']+(['high'] if t==Q or branch=='rank1' else [])+['contact']
    check([k[0] for k in price_list]==names)
    h={k[0]:k[1] for k in price_list}
    peak={};number=0
    if extra:
        cases,w0=extra
        patterns=set(map(tuple,cases))
        check(branch=='rank1' and len(patterns)==len(cases)==33)
        check(all(len(p)==4 and min(p)>=0 and 17<=max(p)==p[0]<=19 for p in patterns))
        check(all(type(q)==int for q in w0) and min(w0[7:])>=0)
        left=0
    for X,Y,V,(s,n,u,v,c,_) in rows(t,branch):
        number+=1
        data=dict(wide=n,hit=int(u>0),high=int(v>0),contact=c)
        for k,r,scale,w in price_list:
            avg=k in ('wide','high') or (t==Q and k=='hit')
            val=1000*dot(w,V if avg else Y)+scale*(s if avg else 1)*(r-121000*data[k])
            check(val<0,(t,branch,X,k,val))
            if k not in peak or val>peak[k]:peak[k]=val
        if extra and not special(X,patterns):
            left+=1
            q=dot(w0,V)
            check(q<0)
            if 'izbor' not in peak or q>peak['izbor']:peak['izbor']=q
    check(number==count and count>0)
    n=2+h['wide']//1000
    summary={'P+Q':n,'stiki 16+ na smer':1+h['contact']//1000}
    if t==Q:
        summary['šopi 16+']=1+n*h['hit']//3000
    else:summary['šopi 16+ skozi vsako P']=1+h['hit']//1000
    if 'high' in h:summary['šopi 17+']=1+n*h['high']//3000
    if extra:
        check(0<left<number)
        summary['izbor']=len(patterns)
        summary['izven izbora']=left
    return (t,branch,number,peak,summary)

def verify(workers=1):
    from concurrent.futures import ProcessPoolExecutor
    check(max(r[1]+2*r[2] for r in profiles(5))==162)
    data=json.loads(Path(__file__).with_name('stik40.json').read_text('ascii'))
    base(data.pop(0))
    extra=data.pop()
    todo=[]
    for t,b in ((P,'all'),(Q,'all'),(P,'zero'),(P,'rank1')):
        row=data.pop(0)
        check(tuple(row[0])==t and row[1]==b)
        todo.append((row,extra if b=='rank1' else None))
    check(not data and extra)
    if workers==1:out=list(map(test,todo))
    else:
        with ProcessPoolExecutor(workers) as pool:out=list(pool.map(test,todo))
    for t,b,n,peak,summary in out:
        print(t,b,n,'maksimumi',peak)
        print(summary)
    z=[r[-1] for r in out]
    print('Mrež',sum(r[2] for r in out),'P ali Q skupaj vsaj',min(p['P+Q'] for p in z))
    check(z[0]['stiki 16+ na smer']>0 and z[1]['šopi 17+']>0)
    print('Nujen je stik dveh 40-kap v vsaj',min(16,17),'točkah.')
if __name__=='__main__':verify(int(sys.argv[1]) if len(sys.argv)>1 else 1)
