"""Odstranitev U brez T s kvadratom vsote majhnih slojev. Glej MAJHNI.md."""
import sys
import json
from pathlib import Path
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
import vrh265
from mnozica import K,v,check

T,U,V,W=K

def valid(x,y):
    a,b,c=v.m.sort(y)
    return vrh265.allowed(*x) and b<=41 and (a<=42 or b<=39)

@lru_cache(None)
def level(x):
    return (x[1]-x[2])%3

def price(w):
    check(len(w)==66 and all(type(q)==int for q in w) and min(w[7:])>=0)
    @lru_cache(None)
    def single(i,a):
        n=U[i]
        p,q=v.m.vh(a)
        return w[2*i]*(364*p-n*(729-n)//2)+w[2*i+1]*(364*q-n*(729-n*n))
    used=[]
    for i in range(3):
        for j,k in enumerate((0,1,-1)):
            begin=9+18*i+6*j
            z=w[begin:begin+6]
            if any(z):used.append((i,k,z))
    def score(A):
        x,y,z=A
        r,s,t=level(x),level(y),level(z)
        val=single(0,x)+single(1,y)+single(2,z)
        val+=w[6]*(364*(x[0]*(y[0]*z[0]+y[1]*z[2]+y[2]*z[1])+
                       x[1]*(y[0]*z[2]+y[1]*z[1]+y[2]*z[0])+
                       x[2]*(y[0]*z[1]+y[1]*z[0]+y[2]*z[2]))-121*102*101*62)
        val+=w[7]*(1-364*(max(x)>=41))+w[8]*(1-364*(max(y)>=42))
        for i,k,(a,b,c,d,e,f) in used:
            g=((s+t,-s,-t)[i]+k*r)%3
            p=A[i][g]
            n=U[i]
            h=364*p-121*n
            sec=1092*(p*(p-1)//2)-120*(n*(n-1)//2)-(n-1)*h
            val+=a*h+b*(243-h)+c*sec+d*((n//2)*(243-h)-sec)
            if e or f:
                B,C=A[(i+1)%3],A[(i+2)%3]
                l,m=U[(i+1)%3],U[(i+2)%3]
                j=364*(B[0]*C[-g]+B[1]*C[(-1-g)%3]+B[2]*C[(-2-g)%3])-121*l*m
                val+=e*j+f*(min(l,m)*(243-h)-j)
        no=int(r==0)
        q2=int(no and x[0]%3==1)
        return val+w[63]*(364*no-121)+w[64]*364*(1-no)+w[65]*(728*no+1-1092*q2)
    return score

def verify():
    count,w,f=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    check(len(f)==1 and f[0][:2]==[1,1])
    lam=f[0][2]
    check(type(lam)==int and lam>0 and type(count)==int)
    score=price(w)
    P=v.m.profiles(265,112)
    C=v.m.critical(265,112,7,P)
    bad={q for q in C if q[0]>=103}|{q for q in P if q[0]>103}|{T}
    hist=[0]*5
    def ext(t,mode,rows):
        rows[0]=[x for x in v.D if x[1]<=40]
        rows[1]=[y for y in rows[1] if y[1]<=41 and (y[0]<=42 or y[1]<=39)]
        def bonus(A):
            x,y,z=A
            m=1
            g=62*(265-62)
            total=0
            for j in range(3):
                a=x[0]+y[j]+z[-j]
                b=x[1]+y[(1+j)%3]+z[(1-j)%3]
                c=265-a-b
                if max(a,b,c)!=102 or min(a,b,c)>64:continue
                q=[(x[i],y[(i+j)%3],z[(i-j)%3]) for i in range(3)]
                q.sort(key=sum,reverse=True)
                if not vrh265.allowed(*q[0]):return None
                if min(a,b,c)==62:
                    if not valid(q[0],q[1]):return None
                    m+=1
                    g+=364*(265*q[2][2]-62**2)
                    total+=score(q)
            hist[m]+=1
            return total+score(A)+lam*m*g
        return rows,bonus,0,0
    n,mx=v.m.grids(U,('any',)*3,6,'base',[0]*7,bad,{},rule=v.rule102,
                   extension=ext,prune_empty=True)
    check(n==count==sum(hist) and mx<0)
    print('Mrež po številu smeri U v šopu',hist[1:],'skupaj',n,'maksimum',mx)
    print('Ob vhodih MAJHNI in FORMA102 je pri 265 prisotna smer',T)
    print('Če še T odpade, je a(7) <=',sum(T)-1)

if __name__=='__main__':verify()
