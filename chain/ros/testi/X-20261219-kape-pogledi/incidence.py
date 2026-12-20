"""Extra integer inequalities and all A roots of a projective line."""
from views import *

def extend(X):
    x,y,z=X
    a,b,c=U[0]
    spec=int(min(x)<=9)
    s=tuple((p[1]-p[2])%3 for p in X)
    v=[]
    C=lambda b:b*(b-1)//2
    for u in terms(U[0]):
        i=dot(u,s)
        h=121*y[i]-40*b
        r=3*(121*C(y[i])-13*C(b))-(b-1)*h
        j=121*sum(x[k]*z[(-i-k)%3] for k in R)-40*a*c
        w=81*121*spec*y[i]-81*19*b-36*h
        v.extend((r,20*(81-h)-r,j,c*(81-h)-j,-w,w+81*9*22))
    for p,q in [(0,1),(1,1),(1,2)]:
        hit=int((s[0]*p+s[2]*q)%3==0)
        K=121*hit-40
        D=121*hit*spec
        v.extend((K,9*D-90-5*K,171+4*K-9*D))
    return v


def variants(X):
    yield X
    for lines in others(X):
        if sorted3(map(sum,lines))==U[0]:
            yield tuple(sorted(lines,key=sum,reverse=True))


def compatible(Y,H,J,pairs):
    x,y=map(sorted3,Y[:2])
    return any(x in H[a] and y in J[b] for a,b in pairs)
