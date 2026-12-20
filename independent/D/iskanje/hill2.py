import numpy as np
from itertools import product
V=np.array(list(product(range(3),repeat=6)),dtype='i')
weights=3**np.arange(5,-1,-1)
def field():
 for v in V[1:]:
  if v[-1]==0:continue
  orbit=[1]; x=1
  for i in range(728):
   x=int(((np.r_[V[x,1:],0]+V[x,0]*v)%3)@weights)
   if x==1: break
   orbit.append(x)
  if len(orbit)==728:return v,np.array(orbit)
def hill():
 v,T=field()
 from itertools import combinations
 for d in (26,52):
  for j0 in combinations(range(1,d),112*d//728-1):
   j=(0,)+j0
   pts=T[np.array(j)[:,None]+np.arange(0,728,d)].ravel()
   R=((-V[pts,None,:]-V[None,pts,:])%3)@weights
   if np.isin(R,pts).sum()==112:return v,j,pts
  break
 for j in range(1,13):
  pts=np.r_[T[::13],T[j::13]]
  R=((-V[pts,None,:]-V[None,pts,:])%3)@weights
  if np.isin(R,pts).sum()==112:return v,j,pts
if __name__=='__main__':
 v,j,A=hill();print(v,j,A)
 H=V[(np.arange(729)>0)&(np.arange(729)<(-V%3)@weights)]
 B=np.array([np.bincount(y,minlength=3) for y in H@V[A].T%3])
 print(np.unique(B,axis=0,return_counts=True))
 S=H[B[:,0]==22]
 K=(V@S.T%3==0).astype('i')
 out=np.setdiff1d(np.arange(1,729),A)
 for c in (A,out):
  print(np.unique(K[c].sum(1),return_counts=True))
  print(np.unique(K[c]@K[A].T,return_counts=True))
 print(np.unique(np.bincount((((V[A,None,:]-V[None,A,:])%3)@weights).ravel(),minlength=729),return_counts=True))


