"""V primeru brez (40,40,22) je nujna ena od petih mrež QQ."""
from pathlib import Path
import sys
import json
from itertools import product,combinations

sys.path.insert(0,str(Path(__file__).resolve().parent))
import stik40_astra as s
from meja import check
from forma102 import profiles

def extra(A):
    r,d,e=[(x[1]-x[2])%3 for x in A]
    centers=[r,(e-r)%3,(-e)%3]
    def local(i,k):
        row=A[i]
        n=sum(row)
        c=(centers[i]+k*d)%3
        a=row[c]
        H=121*a-40*n
        T=363*(a*(a-1)//2)-39*(n*(n-1)//2)-(n-1)*H
        return T,(n//2)*(81-H)-T
    X,Y,Z=A
    J=121*sum(X[i]*Z[(-i-centers[1])%3] for i in range(3))-40*40*23
    q=(2*(40-X[r])+23-Z[-e])%3
    return [local(0,2)[1],J,local(1,2)[0],local(2,1)[0],local(2,2)[0],162-121*q]

def labels(A):
    # Oba velika sloja preberemo neposredno v devetih točkah kvocienta.
    levels=[]
    for j in range(4):
        p=[[],[],[]]
        for a,b in product(range(3),repeat=2):
            h=a if j==0 else (b-(j-1)*a)%3
            p[h].append((a,b))
        sizes=[sum(A[a][b] for a,b in cell) for cell in p]
        if sorted(sizes,reverse=True)==list(s.Q):
            levels.append([set(p[sizes.index(n)]) for n in s.Q[:2]])
    for U,V in combinations(levels,2):
        nums=[]
        for x,y in product(U,V):
            (a,b),=x&y
            nums.append(A[a][b])
        a,b,c,d=nums
        yield a,max(b,c),min(b,c),d

def verify():
    data,w=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    needed={tuple(q) for q in data}
    check(len(needed)==len(data)>0 and all(len(q)==4 and q[0]>=17 for q in needed))
    check(len(w)==35 and all(type(i)==int for i in w) and min(w[7:])>=0)
    check(max(max(h[1:]) for h in profiles(5))==81)
    check(max(h[1]+2*h[2] for h in profiles(5))==162)
    bound=None
    n=out=0
    used=set()
    for A,_,V,stats in s.rows(s.Q,'all'):
        n+=1
        skip=needed.intersection(labels(A)) if stats[3] else set()
        if skip:
            used.update(skip)
            out+=1
            continue
        adds=[0]*6
        count=0
        for B in s.views(A):
            if tuple(sorted(map(sum,B),reverse=True))!=s.Q:continue
            u=extra(sorted(B,key=sum,reverse=True))
            adds=[a+b for a,b in zip(adds,u,strict=True)]
            count+=1
        check(count==stats[0] and len(V)==29)
        score=s.dot(w,V[:25]+adds+V[25:])
        check(score<0,(score,A))
        bound=score if bound is None else max(bound,score)
    check(used==needed and n>out>0)
    print('Mrež',n,'izbor',out,'izven izbora',n-out,'maksimum',bound)
    print('Če P ni, je ob vhodih v PETQQ.md nujna ena od',len(needed),'mrež QQ.')
    for q in sorted(needed):print(q)

if __name__=='__main__':verify()
