"""Dve racionalni mešanici, ki ju eno linearno potrdilo ne loči."""
from pathlib import Path
import sys
import json
from itertools import product
from fractions import Fraction
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from vrh262 import PIVOT as T,v,m,R,check,marks,tables,sieve,ranks,forms


def basis(n):
    for i in range(n):
        a=[0]*n
        a[i]=1
        yield a


def first(x,y,z,sp,dx,dy,dz,tag):
    for w in basis(26):
        part,price=ranks(T,w,tag)
        cost,coefs,flag=v.params(T,'M','A',part,[])
        c=price(sp,dx,dy,dz)
        check(c is not None and not flag)
        d=coefs(x,sp)
        val=sum(cost(j,row,sp,0) for j,row in enumerate((x,y,z)))
        yield c+val+sum(d[i]*y[j]*z[(-i-j)%3] for i,j in product(R,repeat=2))


def quadratic(x,y,z,dx,dy,dz,tag):
    if tag==2:
        yield from forms(x,y,z,dy)
        return
    check(tag==1 and dz==0)
    q=97-y[dy]
    for i,j,k in product(R,repeat=3):
        if i+j+k:yield 486-364*((i*dx*dx+j*q-k*z[0])%3)
    for u in (1,2):
        for j,k in product(R,repeat=2):
            yield 2+364*(dx==0)*(4-3*((-u*x[0]+j*q-k*z[0])%3))


def verify():
    data=json.loads((ROOT/'mesanica262.json').read_text('ascii'))
    check([d['tag'] for d in data]==[1,2])
    X,Y,Z=v.full_rows(T,'M','A')
    allowed=sieve(Z,0,True)
    P=set(m.profiles(262,112))-v.banned(T)
    K,H=tables(108)
    check(len(K)==18 and len(H)==36)
    point=[marks(T,w) for w in basis(225)]
    for case in data:
        tag=case['tag']
        size=295 if tag==1 else 289
        sums=[0]*size
        freq=[0]*len(K)
        W=0
        for line in case['grids']:
            check(len(line)==10 and all(type(z)==int for z in line))
            x,y,z=[tuple(line[i:i+3]) for i in (0,3,6)]
            a=line[-1]
            check(x in X and y in Y and z in Z and a>0)
            sp=int(x[0]<=22)
            check(allowed(x,y,sp)&(1<<Z.index(z)))
            for j in R:
                p=m.sort(tuple(x[i]+y[(i+j)%3]+z[(i-j)%3] for i in R))
                check(p in P)
            dx,dy,dz=[(r[1]-r[2])%3 for r in (x,y,z)]
            vals=list(first(x,y,z,sp,dx,dy,dz,tag))
            vals.extend(quadratic(x,y,z,dx,dy,dz,tag))
            vals.extend(add(x,y,z,sp,0,dx,dy,dz) for add in point)
            for i,c in enumerate(vals):sums[i]+=a*c
            check(len(vals)==size)
            W+=a
            freq[K.index((sp,*x))]+=364*a
        check(W>0 and sums[:16]==[0]*16 and min(sums[16:])>=0)
        check(len(case['hist'])==2 and sum(j for h,j in case['hist'])==W)
        for h,j in case['hist']:
            check(all(type(k)==int for k in h) and h in H and type(j)==int and j>0)
        check(all(sum(h[i]*j for h,j in case['hist'])==n for i,n in enumerate(freq)))
        i=next(i for i,f in enumerate(freq) if f%W)
        print('Oznaka',tag,'mrež',len(case['grids']),'utež',W,'pogojev',size,
              'neceli števec',K[i],Fraction(freq[i],W))
    print('Obe racionalni mešanici prestaneta vse navedene linearne pogoje.')


if __name__=='__main__':
    verify()
