from hill import V,field,weights,np
def hill():
 v,T=field()
 d=52
 O=T[np.arange(d)[:,None]+np.arange(0,728,d)]
 idx=np.full(729,d);idx[O.ravel()]=np.arange(d).repeat(14)
 R=idx[((-V[O[:,0],None,None,:]-V[O[None,:,:],:])%3)@weights]
 for i in range(d):R[i,i,0]=d
 F=[ [set(R[i,j]) for j in range(d)] for i in range(d) ]
 def rec(a,J):
  if len(a)==8:return v,a,O[a].ravel()
  for i in sorted(J):
   if len(J)<8-len(a):return
   J.remove(i)
   if i in F[i][i] or not F[i][i].isdisjoint(a):continue
   b=rec(a+[i],J.difference(F[i][i],*(F[i][k] for k in a)))
   if b:return b
 return rec([0],set(range(1,d))-F[0][0])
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


