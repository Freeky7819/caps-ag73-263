"""Skupni ceni U in V pri 265. Glej KRAJSA264.md. Samo cela števila."""
from pathlib import Path
import sys
import json
from functools import lru_cache

sys.path.insert(0,str(Path(__file__).resolve().parent))
import majhni
import vrh265
from mnozica import K,check,v

T,U,V,W=K

def support(t,y):
    # U ima oddaljeno 101. Pri V zadostuje nevsebovanost 100.
    a,b,c=v.m.sort(y)
    return b<=41 and (t==V or a<=42 or b<=40)

def price_v(w):
    check(len(w)==70 and all(type(z)==int for z in w) and min(w[7:])>=0)

    @lru_cache(None)
    def single(i,a):
        n=V[i]
        p,q=v.m.vh(a)
        return w[2*i]*(364*p-n*(729-n)//2)+w[2*i+1]*(364*q-n*(729-n*n))

    used=[]
    for j in range(3):
        for k in range(3):
            start=8+6*(3*j+k)
            z=w[start:start+6]
            if any(z):used.append((j,k,z))

    def score(B):
        x,y,z=B
        r,s,d=map(majhni.level,B)
        val=single(0,x)+single(1,y)+single(2,z)
        val+=w[6]*(364*(x[0]*(y[0]*z[0]+y[1]*z[2]+y[2]*z[1])+
                       x[1]*(y[0]*z[2]+y[1]*z[1]+y[2]*z[0])+
                       x[2]*(y[0]*z[1]+y[1]*z[0]+y[2]*z[2]))-121*102*100*63)
        val+=w[7]*(1-364*(max(x)>=41))
        for j,k,(a,b,c,e,f,g) in used:
            u=(s+j*r+k*d)%3
            p=y[u]
            h=364*p-121*100
            sec=1092*(p*(p-1)//2)-120*4950-99*h
            val+=a*h+b*(243-h)+c*sec+e*(50*(243-h)-sec)
            if f or g:
                num=364*(x[0]*z[-u]+x[1]*z[(-u-1)%3]+x[2]*z[(-u-2)%3])-121*102*63
                val+=f*num+g*(63*(243-h)-num)
        for i,k in enumerate((r,d,(r+d)%3,(r-d)%3)):
            val+=w[62+i]*(364*(k==0)-121)
        for i,(k,A) in enumerate(((r,x),(d,z))):
            for l in (1,2):
                val+=w[65+2*i+l]*(728*(k==0)+1-1092*(k==0 and A[0]%3==l))
        return val
    return score

def joint(t,row):
    count,w,f=row
    check(t in (U,V) and len(f)==1 and f[0][:2]==[1,1])
    lam=f[0][2]
    check(type(lam)==int and lam>0 and type(count)==int)
    score=majhni.price(w) if t==U else price_v(w)
    P=v.m.profiles(265,112)
    C=v.m.critical(265,112,7,P)
    bad={q for q in C if q>t}|{q for q in P if q[0]>103}
    hist=[0]*5
    b=t[2]

    def ext(t,mode,rows):
        rows[0]=[x for x in v.D if x[1]<=40]
        rows[1]=[y for y in rows[1] if support(t,y)]
        def bonus(A):
            x,y,z=A
            m=1
            g=b*(265-b)
            total=0
            for j in range(3):
                a=x[0]+y[j]+z[-j]
                l=x[1]+y[(1+j)%3]+z[(1-j)%3]
                c=265-a-l
                if max(a,l,c)!=102 or min(a,l,c)>64:continue
                q=[(x[i],y[(i+j)%3],z[(i-j)%3]) for i in range(3)]
                q.sort(key=sum,reverse=True)
                if not vrh265.allowed(*q[0]):return None
                if min(a,l,c)==b:
                    if not support(t,q[1]):return None
                    m+=1
                    g+=364*(265*q[2][2]-b*b)
                    total+=score(q)
            hist[m]+=1
            return total+score(A)+lam*m*g
        return rows,bonus,0,0
    n,mx=v.m.grids(t,('any',)*3,6,'base',[0]*7,bad,{},rule=v.rule102,
                   extension=ext,prune_empty=True)
    check(n==count==sum(hist)>0 and mx<0)
    return n,mx,hist[1:]

def verify():
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    v.m.regime(False,True)
    for t,row in zip((U,V),data,strict=True):
        n,h,counts=joint(t,row)
        print(t,'mreže',counts,'skupaj',n,'maksimum',h,flush=True)
    print('Ob vhodih v KRAJSA264.md sta U in V kot prvi izključeni.')

if __name__=='__main__':verify()
