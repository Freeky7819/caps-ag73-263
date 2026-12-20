"""Celoštevilska preverba zmanjšanja največjega reza pri NC105."""
import sys
import json
from pathlib import Path
from itertools import permutations, product, combinations

sys.path.insert(0,str(Path(__file__).resolve().parent))
import meja as m
from meja import check, entries, sort, cen, vh, layer
from stars import A,N,V,P,S
from face import dot,vec


def geometry():
    for v in V:
        check(sum(N[A[x][y]]==v for x,y in combinations(P,2))==5*(v not in P))
    # 55 posebnih smeri in mreža točk, na katerih se ujemajo projekcije.
    dirs=[u for u in V if u<N[u]]
    special=[]
    for u in dirs:
        v=[dot(vec(u),vec(x)) for x in V]
        p=sort([sum(v[x]==i for x in P) for i in range(3)])
        check(p in ((18,18,9),(15,15,15)))
        if min(p)==9:special.append(v)
    check(len(special)==55)
    for x in V:
        check(sum(v[x]==0 for v in special)==19+36*(x==0)-9*(x in S))
    check(all(A[x][N[y]] not in S for x,y in combinations(P,2)))


def matrices(t,allowed):
    # Izpišemo le matrike, ki prestanejo tudi prečno preverjanje.
    X,Y,Z=[layer(5,n,j) for n,j in zip(t,('full','',''))]
    Y=[p for y in Y for p in ([y,y[::-1]] if y[0]>y[1]>y[2] else [y]) if p[0]<=17 and max(p)<=17]
    Z=[p for z in Z if max(z)<=17 for p in set(permutations(z))]
    val={(x,y,z) for x,y,z in product(range(19),range(18),range(18))
         if x+y+z<=45 and m.fits5((x,y,z),'')}
    for x,y,z in product(X,Y,Z):
        for r in range(3):
            lines=[(x[i],y[(i+r)%3],z[(i-r)%3]) for i in range(3)]
            if not all(line in val for line in lines):break
            p=tuple(map(sum,lines))
            if sort(p) not in allowed:break
            if max(p)>=43 and any(k<43 and max(line)>=18 for k,line in zip(p,lines)):break
        else:yield x,y,z


def branches(t,kind,w):
    from prag102 import forms
    if kind in ('base','extra'):return {('plain',):(None,None,w)}
    check(kind=='fixed' and t in ((43,35,27),(43,34,28),(44,31,30),(44,33,28)))
    D={tuple(k):(n,h,v) for k,n,h,v in w}
    check(len(D)==len(w))
    targets={('all',)}
    if t==(44,31,30):
        targets={('sp',10),('sp',19)}
        targets.update(('c',i,j) for i,j in forms(5) if (i,j)!=(0,81))
        targets.update(('occ',i,j) for i,j in ((0,1),(1,0),(1,1)))
        targets.update(('q',i,j) for i,j in forms(6))
    check(set(D)==targets)
    check(all(type(n)==type(h)==int and n>0 and h<0 for n,h,w in D.values()))
    return D


def fixed(t,X):
    # Točki na različnih nivojih določita afino premico izhodišč.
    # Lokalni premik vsake vrstice za beta + gamma*i premakne tudi njeno izhodišče.
    from math import comb
    i,j=[l for l in range(3) if t[l]%3][:2]
    s=[(v[1]-v[2])%3 for v in X]
    o=[0,0,0]
    for l in (i,j):o[l]=(t[l]*s[l])%3
    f=3-i-j
    o[f]=(-o[i]-o[j])%3
    d=(s[f]-t[f]*o[f])%3
    sp=min(X[0])<=9
    I=[]
    L=[]
    for k,i in product(range(3),repeat=2):
        n=t[i]
        g=(o[i]+k*d)%3
        h=X[i][g]
        H=121*h-40*n
        # 81-kratnika števila sekant v sloju in v celotni kapi, po povprečenju.
        r5=363*comb(h,2)-39*comb(n,2)-(n-1)*H
        Y=[sum(X[l][(g+(l-i)*r)%3] for l in range(3)) for r in range(3)]
        r6=121*sum(comb(w,2) for w in Y)+comb(n,2)-40*comb(sum(t),2)-(sum(t)-1)*H
        w=81*19*n+36*H-81*121*h*sp
        L.extend([r5,(5 if i==0 else n//2)*(81-H)-r5,r6-r5,
                  min(t[j] for j in range(3) if j!=i)*(81-H)-r6+r5,w,81*198-w])
        I.append(H)
        if k==i==0:
            Q=[121*sum((sum(t)-z)%3==l for z in Y)+int((sum(t)-n)%3==l)
               for l in (1,2)]
    C=[121*int((t[2]-X[2][o[2]])%3==l) for l in (1,2)]
    return d,I,C,Q,L


def prove(t,kind,w,allowed,limit=17):
    from dopolni import coefficients
    a,b,c=t
    cases=branches(t,kind,w)
    cs=[u for u in product(range(3),repeat=3) if dot(u,t)==1]
    count=0
    stats={key:[0,None] for key in cases}
    for X in matrices(t,allowed):
        x,y,z=X
        if max(y)>limit:continue
        count+=1
        eq,pos=coefficients(t,'full',X,cs)
        sp=min(x)<=9
        if kind=='base':pos=[]
        else:
            if a<45:eq.append(121*cen(x)-40*a)
            if a==43:
                restored=(18,18,9) if sp else (15,15,15)
                same=any(r-k==2 for r,k in zip(restored,x))
                eq.extend([121*(same and sp)-19,121*(same and not sp)-21])
        if kind=='fixed':
            d,I,C,Q,U=fixed(t,X)
            pos.extend(U)
        for key,(_,_,v) in cases.items():
            E=eq.copy()
            if key[0]=='sp':
                E.extend([121*bool(d)-81,121*int(sp and not d)-key[1]])
            elif key[0] in ('c','occ','q'):
                if d:continue
                E.append(121*bool(d))
                if key[0]=='c':
                    E.extend([C[0]-key[1],C[1]-key[2]])
                else:
                    E.extend([C[0],C[1]-81])
                    if key[0]=='occ':
                        E.extend([I[1]-81*key[1],I[2]-81*key[2]])
                    else:
                        E.extend([I[1],I[2],Q[0]-key[1],Q[1]-key[2]])
            L=pos[:38] if key[0] in ('c','occ','q') else pos
            n,hi=stats[key]
            if n==0:
                check(len(E)+len(L)==len(v) and all(type(u)==int for u in v))
                check(all(u>=0 for u in v[len(E):]))
            val=sum(k*r for k,r in zip(v,E+L))
            check(val<0,(t,key,X,val))
            stats[key]=[n+1,val if hi is None else max(hi,val)]
    for key,(n,h,v) in cases.items():
        check(stats[key][0]>0)
        if kind=='fixed':check(stats[key]==[n,h],(t,key,n,h,stats[key]))
    return count,len(cases),max(h for n,h in stats.values())


def verify():
    m.regime(False)
    geometry()
    data=json.loads(Path(__file__).with_name('prag43.json').read_text(encoding='ascii'))
    for n in (104,105):
        allowed=set(layer(6,n,'nc',True))
        count=total=0
        for p,k,w in data:
            t=tuple(p)
            if sum(t)!=n:continue
            check(t in allowed and t[0]>=43 and t[1]<=40)
            c,b,worst=prove(t,k,w,allowed)
            print(t,k,c,b,worst,flush=True)
            count+=b
            total+=c
            allowed.remove(t)
        print(n,'vej',count,'matrik',total)
        if n==104:
            check((45,40,19) not in allowed)
            print('NC104 ob 45-rezu, drugi rez največ',max(b for a,b,c in allowed if a==45))
        else:
            print('NC105, največji rez <=',max(a for a,b,c in allowed))
            check(max(a for a,b,c in allowed)==42)

if __name__=='__main__':verify()
