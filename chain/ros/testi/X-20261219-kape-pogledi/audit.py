"""Redundant checks of reduction, moments, orientation and coordinate choices."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from close import *

def reps(n,i,mode):
    for a,b in product(range(21),repeat=2):
        c=n-a-b
        if not 0<=c<=20:
            continue
        if i==0 and not a>=b>=c:
            continue
        if i==1 and not (a>=b>=c or a<b<c):
            continue
        if n>=41 and not any(sorted3((a,b,c)) in h for h in
                             (hist()[n] if n==41 else hist()[42][:3] if mode=="full" else hist()[42][-1:])):
            continue
        yield (a,b,c)

def independent(t,mode):
    allowed={n:set().union(*hist()[n]) for n in (41,42)}
    for rows in product(*(reps(n,i,mode) for i,n in enumerate(t))):
        good=True
        profiles=[]
        for r in R:
            lines=tuple(tuple(rows[j][(i+j*r)%3] for j in R) for i in R)
            sizes=tuple(map(sum,lines))
            q=sorted3(sizes)
            if q[0]>42 or q[1]>41 or any(sorted3(v) not in allowed[n]
                    for v,n in zip(lines,sizes) if n>=41):
                good=False
                break
            profiles.append(q)
        if good:
            yield rows,tuple(profiles)

def moments(X,t,mode):
    f=[]
    for i,((a,b,c),n) in enumerate(zip(X,t)):
        d=(3*(a*a+b*b+c*c)-n*n)//2
        cube=27*a*b*c-9*n*(a*b+b*c+a*c)+2*n**3
        f.extend([121*d-n*(243-n)//2,121*cube-n*(243-n*n)])
        if i==0 and mode=="full":
            f.extend([121*(c<10)-55,121*max(9-c,0)-33])
        if i==0 and mode=="delta":
            f.extend(121*((a,b,c)==p)-k for p,k in m.DELTA.items())
    tri=sum(X[0][i]*X[1][j]*X[2][k] for i,j,k in product(R,repeat=3) if (i+j+k)%3==0)
    return f+[363*tri-120*t[0]*t[1]*t[2]]

def sensitive(X,t,mode):
    E,L=make(t,mode,X,None)
    x,y,z=X
    w=(z[1]-z[2])%3
    if t==U[0]:
        s=(x[1]-x[2])%3
        codes=tuple(tag(y,v) for v in (s,w,(s+w)%3,(s-w)%3))
        return E,L,extra_l(X,mode),codes,orient(x,w)
    if t==U[1]:
        return E,L,bc_extra(t,X,mode),rooted(x,(y[2]-y[1]-w)%3)
    if t==U[11]:
        s=residual(x,y,z)
        return E,L,bc_extra(t,X,mode),tag(x,s),tag(y,s)
    return E,L

def audit():
    check(set(U)=={(a,b,104-a-b) for a,b in product(range(43),range(42))
                    if a>=b>=104-a-b>=0})
    for a,mode,_ in cases():
        t=U[a]
        data=dict(diagrams(t,mode,U))
        n=len(data)
        for X,Q in independent(t,mode):
            check(data.pop(X)==Q)
            sig0=sensitive(X,t,mode)
            check(moments(X,t,mode)==sig0[0])
            # Generators of the change of transverse affine functional.
            for e,h,r in [(-1,0,0),(1,1,0),(1,0,1)]:
                Y=tuple(tuple(X[i][(e*j+h+r*i)%3] for j in R) for i in R)
                check(sensitive(Y,t,mode)==sig0)
        check(not data)
        print(t,mode,n,"complete tables,",3*n,"generator checks",flush=True)
    # Check the final histogram banks with explicit coordinates.
    for j in [2,15]:
        K,counts,zero=bank(j)
        direct=set()
        from tagged import classes
        for Y in classes()[j]:
            M=[[sum(dot(u,vec(y))==i for y in Y) for i in R] for u in D]
            for v in V:
                W=Counter(tag(x,dot(vec(v),u)) for x,u in zip(M,D))
                code=bytes(W[p] for p in K)
                if v:
                    direct.add(code)
                else:
                    check(code==zero)
        check(direct==set(counts))
        print("explicit H",j,"marked histograms",len(direct))
    print("AUDIT OK")

if __name__=="__main__":audit()
