from d2x import *
def light(M,p,scope):
 L={}
 f=0
 for h in range(3):
  v=sum(np.roll(M[:,i].astype('i'),-h*i,axis=1) for i in range(3))
  q=M[:,3+h]
  for a,b,w in scope:
   idx=(q[:,0]==a)&(q[:,1]==b)
   if not idx.any():continue
   j=(v[idx].argmin(1)+2*h)%3
   if a not in L:pass
   y=264*M[idx,2,j].astype('i')-p[2]*(264-a-b)
   if isinstance(f,int):f=np.zeros(len(v),dtype='d')
   f[idx]+=w*y
 return f
def search(p,k='DD',R=101,S=101,show=False,scope=[(101,101,1)],z=None):
 r,s=p[:2]
 t0=perf_counter()
 W,M=mat7(r,s,k,R,S)
 n=len(M)
 if not n:print('empty');return
 obj=W[M[:,3:,0],M[:,3:,1]].sum(1)
 target=50424-cost(p)
 print('gen',k,p,n,perf_counter()-t0)
 lt=light(M,p,scope)
 M[:,:3,::-1].sort(axis=-1)
 eq=[(np.ones(n),364)];ine=[]
 if z!=None:eq.append((((M[:,3:,0].astype('i')-M[:,3:,1])%3==0).sum(1),z-Z(p)))
 for i,h in enumerate(k+'U'):
  e,u=spec7(p[i],h,M[:,i])
  if i==1 and k[0]==k[1] and r==s:
   for zz,z0 in [(e,eq),(u,ine)]:
    for j,(xx,yy) in enumerate(zz):
     j0=len(z0)-len(zz)+j
     z0[j0]=(z0[j0][0]+xx,z0[j0][1]+yy)
  else:eq+=e;ine+=u
 tar=next(w for a,b,w in scope if (a,b)==(r,s))*p[2]*(264-p[2])
 ine.append((-lt,tar))
 A,rhs=zip(*eq,*ine);rhs=np.array(rhs)
 A=np.array(A,dtype='d')
 idx=np.random.default_rng(42).integers(n,size=600)
 for it in range(120):
  res=linprog(-rhs,A[:,idx].T,obj[idx],bounds=[(-100000.,100000.)]*len(eq)+[(-100000.,0.)]*len(ine))
  if res.x is None:print(res.message);return
  err=res.x@A-obj;mx=err.max()
  if mx<=1e-4 or (-res.fun-364*mx>target and not show):break
  new=np.argpartition(err,-min(n,60))[-60:]
  idx=np.unique(np.r_[idx,new[err[new]>1e-5]])
 print(n,it,round(-res.fun-364*mx,2),'target',target,'OK' if -res.fun-364*mx>target else '???',round(perf_counter()-t0,2))
 if show:
  print(res.x)
  for v,i in zip(-res.ineqlin.marginals,idx):
   if v>1e-7:print(round(v,3),M[i].tolist(),obj[i],lt[i])
 return -res.fun-364*mx-target,res.x
if __name__=='__main__':
 for z in [None,1093,364]:
  search((101,101,62),show=True,z=z)
 for k in ['TH','HH','TT','DH','DT']:
  search((101,101,62),k=k)
