"""Zgornja meja. Vse matrike so celostevilske, stolpci so tipi projektivnih tock."""
from math import comb,isqrt
from time import perf_counter
from collections import Counter
import json

def system(h,d,e=-1,m=-1):
    # e=-1 da skupno, sibkejso omejitev za vse e. m=-1 ne omejuje maksimuma.
    f = 0 if e<0 else e
    need=40+d-(d if e<0 else e)-int(2*h<=d)
    typ=[]
    for a in range(3):
        for j in range(21):
            if j>h or (a>0 and j>11): continue
            if (11 if a==2 else 20)-j>56-h:continue
            if m>=0 and a==0 and j>m:continue
            r=16+4*a+3*j-h
            if r<int(a==2):continue
            for u in range(3):
                if u>0 and (r>d or a==2):continue
                if u==2 and 2*r>2*d-f:continue
                typ.append((a,j,r,u))
    # Vsaka vrstica je (koeficienti, desna stran)
    eq=[]
    D=(364,121,40,13)
    for k in range(4):
        eq.append(([comb(j,k) for a,j,r,u in typ],D[k]*comb(h,k)))
    for k in range(3):
        eq.append(([a*comb(j,k) for a,j,r,u in typ],(112,22,4)[k]*comb(h,k)))
    eq.append(([int(a==2) for a,j,r,u in typ],h))
    ub=[([max(0,2*r-d) if u==2 else 0 for a,j,r,u in typ],10*(d-f))]
    for v in range(10,21):
        if v*v>8*h:
            ub.append(([int(a==0 and j>=v) for a,j,r,u in typ],h*(v-8)//(v*v-8*h)))
    for t in range(11,20):
        upper=0
        for n in range(1,309):
            s=min(20*n,(h+isqrt(h*h+32*h*n*(n-1)))//2)
            upper=max(upper,s-n*t)
        ub.append(([max(j-t,0) if a==0 else 0 for a,j,r,u in typ],upper))
    if m>=0:
        ub.append(([-int(a==0 and j==m) for a,j,r,u in typ],-1))
        ub.append(([int(a==0 and j>h+8-m) for a,j,r,u in typ],1))
    ub.append(([-u for a,j,r,u in typ],-need))
    return eq,ub

def verify(h,d,e,m,y):
    eq,ub=system(h,d,e,m)
    if not isinstance(y,list) or len(y)!=len(eq+ub):raise ValueError((h,d,e,m))
    if not all(type(v)==int for v in y) or min(y[len(eq):])<0:raise ValueError('predznak')
    mat,b=zip(*(eq+ub))
    def dot(a):return sum(u*v for u,v in zip(a,y))
    if dot(b)>=0 or any(dot(col)<0 for col in zip(*mat)):raise ValueError(('neveljavno',h,d,e,m))
    return -dot(b)

def walk(f):
    for d in range(6):
        for h in range(57):
            if f(h,d,-1,-1):continue
            for e in range(d+1):
                if f(h,d,e,-1):continue
                for m in range(21):
                    if not f(h,d,e,m):raise ValueError(('manjka dokaz',h,d,e,m))

def key(h,d,e,m):return '%d,%d,%d,%d'%(h,d,e,m)
if __name__=='__main__':
    t=perf_counter()
    proofs=json.load(open('vsote.json',encoding='ascii'))
    totals=Counter()
    def one(h,d,e,m):
        y=proofs.get(key(h,d,e,m))
        if y is None:return False
        verify(h,d,e,m,y)
        totals[d]+=1
        return True
    walk(one)
    print('Stevilo potrjenih sistemov po d',sorted(totals.items()))
    print('OK',sum(totals.values()),'s',perf_counter()-t)
