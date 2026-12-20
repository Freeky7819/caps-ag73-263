from lokal import *
import subprocess
def vals(N,n):
 b,c=moments(n,N)
 d=(3**n-1)//2
 return 9*(2*b+N*d)-3*N*N*d,27*(6*c+6*b+N*d)-27*N*(2*b+N*d)+6*N**3*d
def vec(p):
 x=3*p.astype('i')-p.astype('i').sum(-1,keepdims=True)
 return (x*x).sum(-1),(x*x*x).sum(-1)
def dlp(r,s,kind='DD',R=None,show=False):
 if R==None:R=r
 start=perf_counter()
 p=(r,s,264-r-s)
 subprocess.check_call(['./enum.exe','264',str(R),'45',str(r),str(s),'test'])
 M=np.fromfile('test',dtype='uint8').reshape(-1,6,3)
 M[:,:3,::-1].sort(axis=-1)
 sigs=[]
 for h,k in enumerate(kind):
  A=M[:,h];a,b,c=A.T
  if k=='H':
   o=int(p[h]<104);d=112-p[h]+o
   ok=((a<=40+o)&(b<=36+o)&(c>=36-d))|((c<=22+o)&(b>=45-d))
  elif k=='D':
   ok= (b<=41)&((a<=42)|(b<=39)|(p[h]!=101))
  else:continue
  M=M[ok]
 print('filtered',len(M))
 if len(M)==0:return
 Aeq=[np.ones(len(M))]
 beq=[364];Aub=[];bub=[]
 for i,N in enumerate(p):
  for xx,v in zip(vec(M[:,i]),vals(N,6)):
   Aeq.append(xx);beq.append(v)
  if i>=len(kind):continue
  a,b,c=M[:,i].T
  if kind[i]=='D':
   Aub.append(a>=42);bub.append(1)
  if kind[i]=='H':
   ind=(c<=23)
   Aeq.append(ind);beq.append(56)
   Aeq.append(ind*c);beq.append(11*N)
 os=M[:,3:]
 v,w=vec(os)
 u,t=vec(np.array(p))
 obj=((w.sum(1)+36*v.sum(1))//27)
 target=50424-(t+36*u)//27
 if r==s and kind[0]==kind[1]:
  # sym
  for i in [1,2]:Aeq[i]+=Aeq[i+2];beq[i]*=2
  del Aeq[3:5];del beq[3:5]
  if kind[0]=='H':
   Aeq[3]=Aeq[3].astype(int)+Aeq[5];Aeq[4]+=Aeq[6];beq[3]*=2;beq[4]*=2
   del Aeq[5:7];del beq[5:7]
  if kind[0]=='D':
   Aub=[Aub[0].astype(int)+Aub[1]];bub=[2]
 if not Aub:Aub=[np.zeros(len(M))];bub=[1]
 mat=np.array(Aeq+Aub,dtype='float64');rhs=np.array(beq+bub)
 # min obj, dual max rhs*y, mat.T*y<=obj
 idx=np.random.default_rng(42).integers(len(M),size=2000)
 for it in range(120):
  res=linprog(-rhs,mat[:,idx].T,obj[idx],bounds=[(-100000.,100000.)]*len(beq)+[(-100000.,0.)]*len(bub))
  if res.x is None:print(res.message);return
  err=res.x@mat-obj
  if max(err[:10])>1e10: print('err')
  mx=err.max()
  if mx<=1e-4 or -res.fun-364*mx>target:break
  new=np.argpartition(err,-100)[-100:]
  idx=np.unique(np.r_[idx,new[err[new]>1e-5]])
 print(kind,it,-res.fun,mx,'target',target,'dual',res.x,perf_counter()-start)
 if not show:return
 for v,i in zip(-res.ineqlin.marginals,idx):
  if v>1e-7:print(round(v,3),M[i].tolist(),obj[i])
if __name__=='__main__':
 for r,s in [(100,100),(101,101),(101,100),(102,102),(103,103),(104,104)]:
  for k in (['DD','HD','HH'] if r<=101 else ['HH']):
   dlp(r,s,k,show=True)
