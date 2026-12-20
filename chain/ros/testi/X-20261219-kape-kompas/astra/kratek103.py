"""Od dveh števil pri 101 do P103. Predpostavki in dokaz v KRATEK103.md."""
from itertools import product, permutations
from pathlib import Path
import json

def check(ok):
    if not ok:raise ValueError("Neveljavno potrdilo.")

def profiles(n,limit):
    return [(x,y,n-x-y) for x in range(limit+1) for y in range(x+1) if 0<=n-x-y<=y]

def basic(x,vol):
    n=sum(x)
    a,b,c=x
    l=(vol-1)//2
    v=a*a+b*b+c*c-a*b-a*c-b*c
    h=(3*a-n)*(3*b-n)*(3*c-n)
    return [l*v-n*(vol-n)//2,l*h-n*(vol-n*n)]

def form(a,w):
    check(len(a)==len(w))
    return sum(i*j for i,j in zip(a,w))

def load(row,n):
    k,h,w=row
    check(all(type(q)==int for q in [k,h,*w]) and h>0 and k>=0 and min(w[n:])>=0)
    return k,h,w

T=(40,40,23)
R=range(3)

def initial():
    for q in profiles(103,45):
        if q[1]>41:continue
        row=basic(q,729)+[3-364*sum(b>=41 for b in q),1-364*(q[0]>=42)]
        yield row,364*int(q==T)

def cases():
    x,y,z=T
    terms=[u for u in product(R,repeat=3) if sum(a*b for a,b in zip(u,T))%3==1]
    check(len(terms)==9)
    A=profiles(x,20)
    B=[e for y0 in profiles(y,20) for e in ([y0,y0[::-1]] if y0[0]>y0[1]>y0[2] else [y0])]
    C=[e for z0 in profiles(z,20) for e in sorted(set(permutations(z0)))]
    for p,q,r in product(A,B,C):
        cuts=[p[i]+q[(i+j)%3]+r[(i-j)%3] for j in R for i in R]
        if max(cuts)>45:continue
        big=sum(s>=42 for s in cuts)
        middle=sum(s>=41 for s in cuts)
        if big>1 or middle>3:continue
        a=basic(p,243)+basic(q,243)+basic(r,243)
        mixed=sum(p[i]*q[j]*r[(-i-j)%3] for i,j in product(R,repeat=2))
        a.append(363*mixed-120*x*y*z)
        i,j,k=(v[1]-v[2] for v in (p,q,r))
        for g,l,f in terms:
            s=(y*l-z*f)%3
            d=(g*i+l*j+f*k)%3
            h=121*(p,q,r)[s][d]-40*T[s]
            a.extend([h,81-h])
        a.append(1-121*big)
        yield a,121*middle

def verify():
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    check(len(data)==2)
    limits=[]
    for row,n,fun in zip(data,(2,7),(initial,cases),strict=True):
        k,h,w=load(row,n)
        count=0
        high=None
        for a,b in fun():
            val=1000*form(a,w)+h*(k-1000*b)
            check(val<0)
            count+=1
            if high is None or high<val:high=val
        check(count>0)
        limits.append(k//1000+1)
        print(fun.__name__,count,'maksimum',high,'najmanj',limits[-1])
    check(limits[0]>0 and limits[1]>3)
    print('Ob obeh vhodih pri 101 je največja oddaljena kapa v šestih razsežnostih velika največ',sum(T)-1)

if __name__=='__main__':verify()
