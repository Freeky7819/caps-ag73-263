from d2x import *
from scipy.sparse import hstack,vstack,csr_matrix,csc_matrix,eye
import clarabel as cl
import os
def prob(roots):
 start=perf_counter()
 names=[]
 for p in roots:
  names.extend([(p,s) for s in ['D','a2','a3','b2','b3','c2','c3','excA','excB']])
 b=len(roots);k=len(names)
 def pack(i,j):return max(i,j)*(max(i,j)+1)//2+min(i,j)
 m=b*(b+1)//2
 lookup=np.zeros((102,102),dtype='i')-1
 for i,p in enumerate(roots):lookup[p[:2]]=i
 ds=np.indices((3,3)).reshape(2,9)
 dirs=np.array([ds[0],ds[1],(ds[1]+2*ds[0])%3,(ds[1]+ds[0])%3])
 val=np.array([vals(n,6) for n in range(102)],dtype='i')
 C=np.array([cost(p) for p in roots])
 def block(M,i):
  n=len(M)
  y=np.column_stack([np.full(n,i),lookup[M[:,3:,0],M[:,3:,1]]])
  ix=np.flatnonzero(y.max(1)<=i)
  G=M[ix,:3].reshape(-1,9).astype('i')
  y=y[ix];Dtot=C[i]+W[M[ix,3:,0],M[ix,3:,1]].sum(1,dtype='i')
  R=(G@(dirs[:,None,:]==np.arange(3)[None,:,None]).reshape(12,9).T.astype('i')).reshape(-1,4,3)
  valid=np.ones(len(G),bool)
  A=np.zeros((len(G),k+m),dtype='i')
  for j in range(4):
   rows=np.flatnonzero(y[:,j]>=0)
   if not len(rows):continue
   v=y[rows,j]
   p=R[rows,j]
   r=np.argsort(-p,axis=1)
   F=(G[rows][:,np.argsort(dirs[j])]).reshape(-1,3,3)[np.arange(len(rows))[:,None],r]
   sizes=F.sum(2,dtype='i')
   Fs=np.sort(F[:,:2],axis=2)
   valid[rows]&=(Fs[:,:,1]<=41).all(1)&(~((sizes[:,:2]==101)&(Fs[:,:,2]>=43)&(Fs[:,:,1]>=40))).all(1)
   ff=3*F-sizes[:,:,None]
   xx=[364*Dtot[rows]-363*C[v]-50424]
   for l in range(3):
    for power in [2,3]:
     xx.append(364*(ff[:,l]**power).sum(1,dtype='i')-val[sizes[:,l],power-2])
   xx.extend(1-364*(Fs[:,:,2]>=42).T)
   for a,vec1 in enumerate(xx):A[rows,9*v+a]+=vec1
   t=sizes[:,2]
   A[rows,k+v*(v+3)//2]+=t*(264-t)
   for u in range(j):
    sel=np.flatnonzero(y[rows,u]>=0)
    if not len(sel):continue
    ix2=rows[sel];w=y[ix2,u]
    flag=(dirs[j]==r[sel,2,None])&(dirs[u]==R[ix2,u].argmin(1)[:,None])
    z=(G[ix2]*flag).sum(1)
    a=np.maximum(w,v[sel])
    A[ix2,k+a*(a+1)//2+np.minimum(w,v[sel])]+=728*(264*z-t[sel]*R[ix2,u].min(1))
  return A[valid]
 out=[];types=[]
 for i,p in enumerate(roots):
  f='ddm%d.bin'%i
  if not os.path.exists(f) or os.path.getsize(f)==0:
   W,M=mat7(*p[:2],'DD',101,101,f='ddd')
   j=0
   with open(f,'wb') as file:
    for l in range(0,len(M),100000):
     A=block(M[l:l+100000],i); A.tofile(file);j+=len(A)
  A=np.memmap(f,mode='r',dtype='i').reshape(-1,k+m)
  print(i,len(A),perf_counter()-start)
  out.append(A)
 scale=np.maximum(1,np.maximum.reduce([np.maximum(A.max(0),-A.min(0)) for A in out])).astype(float)
 scale[k:]=1e6
 return out,scale
def solve(roots,x,scale):
 b=len(roots);k=9*b;m=b*(b+1)//2
 l=k+m+1
 t=perf_counter()
 d=np.tril_indices(b)
 scale=scale.copy();scale[k:]*=np.where(d[0]==d[1],1.,np.sqrt(2))
 B=eye(l,format='csr')
 bs=np.array([0 if j%9>=7 else 1 for j in range(k)])
 reg=vstack([B[:k],-B[:k],csr_matrix(B[k+np.arange(b)*(np.arange(b)+3)//2].sum(0)),-B[k:-1]],format='csr')
 rhs=np.r_[np.ones(k),bs,10,np.zeros(m)]
 settings=cl.DefaultSettings();settings.verbose=False;settings.max_threads=1
 settings.direct_solve_method='qdldl'
 goal=np.r_[np.zeros(k+m),-1.]
 keep=np.concatenate([a[np.random.default_rng(42).integers(len(a),size=100)] for a in x])
 for it in range(100):
  A=csr_matrix(np.column_stack([keep/scale,np.ones(len(keep))]))
  AA=vstack([A,reg],format='csc')
  bb=np.r_[np.zeros(len(keep)),rhs]
  K=[cl.NonnegativeConeT(len(keep)+2*k+1),cl.PSDTriangleConeT(b)]
  res=cl.DefaultSolver(eye(l,format='csc')*1e-6,goal,AA,bb,K,settings).solve()
  v=np.array(res.x)
  new=[];mx=-1e9
  if v[-1]<1e-9: print('no',it,v[-1]);return
  for a in x:
   # all columns
   c=np.concatenate([aa@(v[:-1]/scale) for aa in np.array_split(a,10)])
   mx=max(mx,c.max())
   stop=len(c)//200*200
   jj=np.arange(0,stop,200)+c[:stop].reshape(-1,200).argmax(1)
   jj=np.r_[c.argmax(),jj[np.argpartition(-c[jj],30)[:30]]]
   jj=np.unique(jj[c[jj]>-v[-1]+1e-10])
   if len(jj):new.append(a[jj])
  print(it,res.status,len(keep),v[-1],-mx,round(perf_counter()-t,2))
  if mx< -1e-8:
   np.savez('d2far.npz',v=v,scale=scale);print('success');return
  keep=np.concatenate([keep[np.argsort(-np.array(res.z[:len(keep)]))[:1200]]]+new)
if __name__=='__main__':
 roots=[(101,101,62),(101,100,63),(100,100,64),(101,99,64),(100,99,65),(99,99,66),(101,98,65)]
 solve(roots,*prob(roots))

