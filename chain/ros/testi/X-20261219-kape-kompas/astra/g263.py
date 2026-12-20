"""Če je pri 263 prva kritična G, njen prvi sloj ne more biti oddaljen. Pogoji v G263.md."""
from pathlib import Path
import sys
import json
from itertools import product
from functools import lru_cache

sys.path.insert(0,str(Path(__file__).resolve().parent))
import meja as m
from meja import check

G=(101,99,63)
def clean(p):
    a,b,c=m.sort(p)
    n=a+b+c
    return n-90<=c<=22 or (a<=40 and b<=36 and c>=n-76)
def reach(p):
    a,b,c=m.sort(p)
    n=a+b+c
    return n-91<=c<=23 or (a<=41 and b<=37 and c>=n-77)
def valid(p):
    a,b,c=m.sort(p)
    n=a+b+c
    if n>112:return False
    if n>=104:return clean(p)
    if n==103:return reach(p)
    return True

def branch(mode,rec):
    size,w=rec
    check(all(type(i)==int for i in w) and min(w[7:])>=0)
    check(len(w)==37+(mode=='N'))
    @lru_cache(None)
    def rule(d,x,y):
        check(d==6)
        return [v for v in range(46) if valid((x,y,v))]
    def extension(t,mm,rows):
        rows[0]=[x for x in rows[0] if x[1]<=41 and (x[0]<=42 or x[1]<=39)]
        rows[1]=[y for y in rows[1] if (y[1]<=41 if mode=='D' else reach(y))]
        coeff=[tuple(w[i:i+3]) for i in range(len(w)-27,len(w),3)]
        @lru_cache(None)
        def xpart(x,y,z):
            c=2*(x[1]-x[2])
            p=w[7]*(2-364*sum(a>=41 for a in x))+w[8]*(1-364*sum(a>=42 for a in x))
            js=[0,0,0]
            for (i,j),(u,v,s) in zip(product(range(3),repeat=2),coeff,strict=True):
                k=(c+i*y+j*z)%3
                a=x[k]
                h=364*a-121*101
                p+=u*h+v*(1092*(a*(a-1)//2)-120*5050-100*h)
                js[k]+=s
            return p,*js
        @lru_cache(None)
        def ypart(y):
            if mode=='D':return w[9]*(1-364*(max(y)>=42))
            return w[9]*(364*(min(y)<=23)-56)+w[10]*(364*max(0,23-min(y))-14*11)
        def bonus(X):
            x,y,z=X
            p,j0,j1,j2=xpart(x,(y[1]-y[2])%3,(z[1]-z[2])%3)
            a,b,c=y
            d,e,f=z
            return (p+ypart(y)+364*(j0*(a*d+b*f+c*e)+j1*(a*f+b*e+c*d)+j2*(a*e+b*d+c*f))
                    -121*99*63*(j0+j1+j2))
        return rows,bonus,0,0
    C=m.critical(sum(G),112,7,m.profiles(sum(G),112))
    check(G in C)
    count,peak=m.grids(G,('any',)*3,6,'base',w[:7],{t for t in C if t>G},{},
                       rule=rule,extension=extension)
    check(count==size and count>0 and peak<0)
    print(mode,'mrež',count,'največja cena',peak,flush=True)
    return count,peak

def verify():
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    check(set(data)=={'D','N'})
    out=[branch(k,data[k]) for k in ('D','N')]
    print('Mrež',sum(t[0] for t in out),'največja cena',max(t[1] for t in out))
    print('Pod pogoji v G263.md, če je prva kritična',G,'je sloj 101 blizu.')
if __name__=='__main__':verify()
