"""Neposredni preizkus Carbonovega predloga, standardna knjižnica."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent
V=list(product(range(3),repeat=5))
O=(0,)*5
D=[x for x in V if x!=O and next(a for a in x if a)==1]


def check(ok):
    if not ok:raise ValueError("neveljaven podatek")


def third(x,y):
    return tuple((-a-b)%3 for a,b in zip(x,y))


def level(X,u):
    c=Counter(sum(a*b for a,b in zip(u,x))%3 for x in X)
    return tuple(c[i] for i in range(3))


def v(x):
    a,b,c=x
    return a*a+b*b+c*c-a*b-b*c-c*a


def read(name,n):
    lines=(ROOT/(name+'.txt')).read_text('ascii').splitlines()
    check(all(len(x)==6 and set(x)<=set('012') for x in lines))
    K={tuple(map(int,x)) for x in lines}
    check(len(K)==len(lines)==n)
    return K


def layer(X,Y,Z):
    # Notranje in prečne sekante s sredino v sloju Z.
    R=Counter(third(x,y) for x,y in combinations(Z,2))
    H=Counter(third(x,y) for x in X for y in Y)
    check(not (set(R)|set(H))&Z)
    n,a,b=len(Z),len(X),len(Y)
    q1=n**4
    q2=a*a*b*b
    q3=-40*n*n*a*b
    for u in D:
        x,y,z=level(X,u),level(Y,u),level(Z,u)
        q1+=2*v(z)**2
        q2+=2*v(x)*v(y)
        # Štejemo enake vsote v F₃. Vrstni red obeh točk Z je pomemben.
        zz=[sum(z[i]*z[(k-i)%3] for i in range(3)) for k in range(3)]
        xy=[sum(x[i]*y[(k-i)%3] for i in range(3)) for k in range(3)]
        q3+=sum(p*q for p,q in zip(zz,xy))
    check(q1==243*(n+4*sum(w*w for w in R.values())))
    check(q2==243*sum(w*w for w in H.values()))
    check(q3==162*sum(w*H[p] for p,w in R.items()))
    return R,H


def moments(Z,R,H):
    check(not (set(R)|set(H))&Z)
    check(all(p in V and type(h)==int and h>=0 for p,h in H.items()))
    return [sum(R.values()),sum(H.values()),sum(i*i for i in R.values()),
            sum(i*i for i in H.values()),sum(i*H[p] for p,i in R.items())]


def inspect(K):
    r=Counter(third(x,y) for x,y in combinations(K,2))
    check(not set(r)&K)
    profile=Counter(r.values())
    X=[{x[1:] for x in K if x[0]==i} for i in range(3)]
    data=[]
    for i,Z in enumerate(X):
        R,H=layer(X[(i+1)%3],X[(i+2)%3],Z)
        check(all(R[p]+H[p]==r[(i,)+p] for p in V))
        data.append((Z,R,H))
    print(len(K),'sloji',list(map(len,X)),'največ',max(r.values()),
          'polna',len(K)+len(r)==729,'energija',sum(w*w for w in r.values()))
    print('  histogram',sorted(profile.items()))
    return data,profile


def recover(data):
    # Samo Z in uteži iz Z potrebujejo polne koordinate.
    (Z,R,_),(X,_,_),(Y,_,_)=data
    W={p:k*(k-1) for p,k in R.items() if k>=2}
    check(len(W)==1)
    p,weight=next(iter(W.items()))
    total=-40*sum(W.values())*len(X)*len(Y)
    for u in D:
        x,y=level(X,u),level(Y,u)
        w=[0,0,0]
        for q,a in W.items():
            w[sum(i*j for i,j in zip(u,q))%3]+=a
        total+=sum(w[(-i-j)%3]*x[i]*y[j] for i,j in product(range(3),repeat=2))
    t,rem=divmod(total,81*weight)
    check(rem==0)
    return R[p]+t



def heights(u):
    return [sum(a*b for a,b in zip(u,x))%3 for x in V]


def fits(z,j,k):
    return z[j]//2+min(z[(j+1)%3],z[(j+2)%3])>=k


def decode(S):
    # Bit i predstavlja i-to možno središče iz V.
    check(len(S)==22 and {third(x,O) for x in S}==S and O not in S)
    projections=[heights(u) for u in D]
    masks=[[sum(1<<i for i,t in enumerate(row) if t==j) for j in range(3)]
           for row in projections]
    cols=[tuple(row[V.index(x)] for row in projections) for x in sorted(S)]
    orig=[level(S,u) for u in D]
    P={x[1:] for x in read('druga90',90) if x[0]==1}
    check({(t,tuple(sorted(level(P,u)))) for u,t in zip(D,orig)}==
          {((4,9,9),(9,18,18)),((10,6,6),(15,15,15))})
    low=[level(P,u).index(9) if z[0]==4 else None for u,z in zip(D,orig)]
    def bits(indices):
        return sum(1<<i for i in indices)
    lows=[bits(i for i,row in enumerate(projections) if row[V.index(x)]==low[i]) for x in P]
    planes=[bits(i for i,row in enumerate(projections) if row[q]==0) for q in range(1,len(V))]
    cases=Counter()
    for d in range(6):
        dist=Counter()
        forced=Counter()
        for lost in combinations(cols,d):
            remaining=(1<<len(V))-1
            single=0
            ties=Counter()
            T=0
            for i,base in enumerate(orig):
                z=list(base)
                for col in lost:
                    z[col[i]]-=1
                check(fits(z,0,11-d))
                a,b=fits(z,1,11-d),fits(z,2,11-d)
                if d==3:
                    profile=[internal(z,j) for j in range(3) if fits(z,j,8)]
                    check(max(profile)==profile[0])
                    if profile.count(profile[0])>1:
                        ties[base[0]]+=1
                        T|=1<<i
                if not a:remaining &= ~masks[i][1]
                if not b:remaining &= ~masks[i][2]
                if not a and not b:single+=1
            if d==3:
                left=S-{sorted(S)[cols.index(c)] for c in lost}
                k=sum(third(x,O) in left for x in left)//2
                cases[k,ties[4],ties[10],max((T&m).bit_count() for m in lows),
                      max((T&m).bit_count() for m in planes)]+=1
            check(remaining & 1)
            dist[remaining.bit_count()]+=1
            forced[single]+=1
        check((max(dist)==1)==(d<=4))
        print('  Velikost',22-d,'število kandidatov in pogostost',sorted(dist.items()),
              'enolični nivoji in pogostost',sorted(forced.items()))



    check(cases=={(8,7,43,3,25):1320,(9,0,30,0,30):220})
    print('  Pari, izenačenja pri 4 in 10, c, h',sorted(cases.items()))
    for (k,a,b,c,h) in sorted(cases):
        for e in range(4):
            loss=a*81+9*6*c+h*e*(6-e)
            print('  Pri vsaj',k,'parih ter slojih',45-e,39+e,'je H vsaj',39-loss//81)


def internal(z,j):
    return z[j]*(z[j]-1)//2+z[(j+1)%3]*z[(j+2)%3]


def unlabelled(data):
    (Z,_,_),(X,_,_),(Y,_,_)=data
    k=len(Z)-11
    t=21
    lower=t*(40*len(Z)*(len(Z)-1)//2+81*k)-40*len(X)*len(Y)
    for u in D:
        z,x,y=level(Z,u),level(X,u),level(Y,u)
        lower+=min(sum(x[i]*y[(-i-j)%3] for i in range(3))-t*internal(z,j)
                   for j in range(3) if fits(z,j,k))
    print('  Pri vsaj',k,'parih in t=21 dobimo 81 H >=',lower,'torej H >=',max(0,-(-lower//81)))


def read_peak(data):
    # Uporabi samo označene projekcije, tudi za ponovni izračun R.
    (Z,_,_),(X,_,_),(Y,_,_)=data
    candidates=set(range(len(V)))
    rows=[]
    for u in D:
        z,x,y=level(Z,u),level(X,u),level(Y,u)
        row=heights(u)
        candidates={i for i in candidates if fits(z,row[i],len(Z)-11)}
        rows.append((row,z,x,y))
    if len(candidates)!=1:
        return len(candidates),None
    i=candidates.pop()
    total=-40*(len(Z)*(len(Z)-1)//2+len(X)*len(Y))
    for row,z,x,y in rows:
        j=row[i]
        total+=z[j]*(z[j]-1)//2+z[(j+1)%3]*z[(j+2)%3]
        total+=sum(x[t]*y[(-t-j)%3] for t in range(3))
    check(total%81==0)
    return 1,total//81


def verify():
    cert=json.loads((ROOT/'odmev.json').read_text('ascii'))
    check(len(D)==121)
    A,B,C=[inspect(read(name,n)) for name,n in
             [('mrzla90',90),('druga90',90),('vmesna94',94)]]
    for (_,hist),n in [(A,90),(C,94)]:
        check(n+sum(hist.values())==729)
        print('  Pri velikosti',n,'je presek s poljubno 112-kapo največ',56+max(hist))
        check(56+max(hist)<84)
    check(max(A[1])<=13)
    warm=sorted((k for k,m in C[1].items() for _ in range(m) if 15<=k<=34),reverse=True)
    check(warm==cert['warm'])
    print('  Središča v pasu 15..34 pri 94',warm)
    check([moments(*p) for p in A[0]]==[moments(*p) for p in B[0]])
    check(all([v(level(X,u)) for X,_,_ in A[0]]==[v(level(X,u)) for X,_,_ in B[0]] for u in D))
    check(max(A[1])!=max(B[1]))
    print('Enaki trije momenti po slojih pri obeh 90-kapah, različna maksimuma',max(A[1]),max(B[1]))
    # Dopolnitev druge 90-kape in vseh petih modelov 103.
    small=read('druga90',90)
    first={p[1:] for p in small if p[0]==1}
    S=set(V)-{tuple((x-y)%3 for x,y in zip(a,b)) for a in first for b in first}
    hill=small|{(0,)+s for s in S}
    check(len(hill)==112 and not any(third(x,y) in hill for x,y in combinations(hill,2)))
    decode(S)
    check(len(cert['tests'])==5)
    for item in cert['tests']:
        K=read(item['file'].removesuffix('.txt'),103)
        check(K<hill)
        rec=inspect(K)
        Z,R,real=rec[0][0]
        check([len(X) for X,_,_ in rec[0]]==item['sizes'])
        target=moments(Z,R,real)
        fake=Counter()
        for i,counts in item['fake']:
            nodes=[p for p in V if p not in Z and R[p]==i]
            values=[a for a,n in counts for _ in range(n)]
            check(len(nodes)==len(values))
            fake.update(dict(zip(nodes,values)))
        check(set(fake)==set(V)-Z and target==moments(Z,R,fake))
        rest=max(max((s+t).values()) for _,s,t in rec[0][1:])
        hi=max(rest,max((R+fake).values()))
        # En sam vrh pri R=k, drugod 0 ali 1.
        k=max(R.values())
        check(k>1 and sorted(R.values())==[1]*(len(R)-1)+[k])
        n1=len(R)-1
        n0=243-len(Z)-n1-1
        total,e,mix=target[1],target[3],target[4]
        def possible(b):
            for t in range(b-k+1):
                s1=mix-k*t
                s0=total-t-s1
                if not (0<=s1<=n1*(b-1) and 0<=s0<=n0*b):continue
                if t*t+minimum(n0,s0)+minimum(n1,s1)<=e:return True
            return False
        lo=next(b for b in range(hi+1) if possible(b))
        check(lo==hi<max(rec[1]))
        print('  Vsoti R,H in momenti R²,H²,RH',target)
        unlabelled(rec[0])
        choices,peak=read_peak(rec[0])
        check((choices,peak)==((243,None) if len(Z)==13 else (1,47)))
        print('  Filter za pare',choices,'kandidatov, neposredno iz projekcij',peak)
        recovered=recover(rec[0])
        check(recovered==max(rec[1])==47)
        print('  Dejanski maksimum',max(rec[1]),'minimum v sprostitvi za eno smer',hi,
              'z dodatno utežjo',recovered)


def minimum(n,s):
    q,b=divmod(s,n)
    return (n-b)*q*q+b*(q+1)**2


if __name__=='__main__':verify()
