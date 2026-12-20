from views import *
import numpy as np
from scipy.optimize import linprog
from functools import lru_cache
import sys,time

@lru_cache(None)
def raw(a,mode):
    t=U[a]
    st=time.time()
    panels={i:panel(n,mode if i==0 else "",-1) for i,n in enumerate(t) if n>=41}
    banks={i:sorted(set().union(*hs)) for i,hs in panels.items()}
    tab=[]
    for X,p in diagrams(t,mode,U):
        E,B=make(t,mode,X,p)
        tab.append((E,B,tuple(sig(q) for q in p),[banks[i].index(sorted3(X[i])) for i in panels],X))
    e,l,y,z,x=map(np.array,zip(*tab))
    ct=sum(np.eye(len(U),dtype=np.int64)[y[:,i]] for i in R)
    G=121*ct+np.eye(len(U),dtype=int)[a]
    print('raw',a,mode,len(e),e.shape,l.shape,round(time.time()-st,2),flush=True)
    return e,l,G,z,x,panels,banks

def view(a,mode,allowed,ids=None):
    e,l,G,z,x,panels,banks=raw(a,mode)
    sel=np.all(G[:,[i for i,t in enumerate(U) if t not in allowed]]==0,axis=1)
    if ids is None:ids=[-1]*len(panels)
    hs=[H if i<0 else [H[i]] for H,i in zip(panels.values(),ids)]
    for j,(H,S) in enumerate(zip(hs,banks.values())):
        good=np.array([any(p in h for h in H) for p in S])
        sel&=good[z[:,j]]
    count=sum(map(len,hs))
    n=int(sel.sum())
    mats=[np.ones((n+count,1),dtype=int)]
    mats[0][n:]=0
    mats.append(np.pad(e[sel],((0,count),(0,0))))
    start=n
    for j,(H,S) in enumerate(zip(hs,banks.values())):
        a1=np.zeros((n+count,len(S)),dtype=np.int64)
        a1[:n]=np.eye(len(S),dtype=int)[z[sel,j]]*121
        a1[start:start+len(H)]=[[-h.get(p,0) for p in S] for h in H]
        start+=len(H)
        mats.append(a1)
    return np.column_stack(mats),np.pad(l[sel],((0,count),(0,0))),np.pad(G[sel],((0,count),(0,0))),sel

crit=[U.index(p) for p in CR]
wide=[i for i,p in enumerate(U) if p[0]>=41]
def calc(v,obj=crit,verb=False):
    E,L,G,_=v
    b=np.zeros(E.shape[1])
    b[0]=1
    r=linprog(G[:,obj].sum(axis=1),A_eq=E.T,b_eq=b,A_ub=-L.T,b_ub=np.zeros(L.shape[1]),method="highs-ds")
    if verb and r.success:
        z=r.x@G
        print({i:round(y,3) for i,y in enumerate(z) if y>1e-6})
    return r
if __name__=="__main__":
    for j,p in enumerate(CR):
        i=U.index(p)
        if len(sys.argv)>1 and j not in map(int,sys.argv[1:]): continue
        for mode in m.fullmode(p[0]):
            v=view(i,mode,set(U)-set(CR[:j]))
            for obj in [crit,wide]:
                r=calc(v,obj,obj==crit)
                print("trial",j,mode,v[0].shape,r.status,r.fun,flush=True)
